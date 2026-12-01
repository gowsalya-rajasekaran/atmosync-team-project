
-- Week 3: Spoilage Arbitrage Analysis
--
-- DEMO ASSUMPTIONS:
-- 1. Base shelf life is assumed to be 48 hours.
-- 2. Temperature above 5 C reduces estimated shelf life by 8 hours per degree.
-- 3. Humidity above 90% reduces estimated shelf life by 0.5 hours per percentage point.
-- 4. At-risk status is assigned when estimated shelf life is 36 hours or less.
-- 5. Market prices and coordinates are illustrative demo data.
-- 6. Distance is straight-line distance, not actual road distance.
-- 7. Travel time uses the latest recorded GPS speed.
-- These calculations are project demonstration heuristics, not food-safety predictions.

WITH latest_sensors AS (
    SELECT *
    FROM {{ ref('stg_avocado_sensors') }}
    QUALIFY ROW_NUMBER() OVER (
        PARTITION BY CONTAINER_ID
        ORDER BY EVENT_TIMESTAMP DESC, INGESTED_AT DESC
    ) = 1
),

latest_gps AS (
    SELECT *
    FROM {{ ref('stg_container_gps') }}
    QUALIFY ROW_NUMBER() OVER (
        PARTITION BY CONTAINER_ID
        ORDER BY LOCATION_TIMESTAMP DESC, INGESTED_AT DESC
    ) = 1
),

container_risk AS (
    SELECT
        s.CONTAINER_ID,
        s.EVENT_TIMESTAMP,
        s.COMMODITY,
        s.QUANTITY_KG,
        s.TEMPERATURE,
        s.HUMIDITY,
        s.VIBRATION,

        g.ROUTE_ID,
        g.TRANSPORT_MODE,
        g.LATITUDE AS CURRENT_LATITUDE,
        g.LONGITUDE AS CURRENT_LONGITUDE,
        g.SPEED_KMH,
        g.LOCATION_TIMESTAMP,

        GREATEST(
            0,
            48
            - GREATEST(s.TEMPERATURE - 5, 0) * 8
            - GREATEST(s.HUMIDITY - 90, 0) * 0.5
        ) AS ESTIMATED_TIME_TO_SPOIL_HOURS,

        CASE
            WHEN g.CONTAINER_ID IS NULL THEN 'LOCATION_UNAVAILABLE'
            WHEN
                GREATEST(
                    0,
                    48
                    - GREATEST(s.TEMPERATURE - 5, 0) * 8
                    - GREATEST(s.HUMIDITY - 90, 0) * 0.5
                ) <= 36
            THEN 'AT_RISK'
            ELSE 'NORMAL'
        END AS SPOILAGE_RISK_STATUS

    FROM latest_sensors s
    LEFT JOIN latest_gps g
        ON s.CONTAINER_ID = g.CONTAINER_ID
),

market_distances AS (
    SELECT
        c.*,
        m.MARKET_ID,
        m.MARKET_NAME,
        m.LATITUDE AS MARKET_LATITUDE,
        m.LONGITUDE AS MARKET_LONGITUDE,
        m.PRICE_PER_KG AS MARKET_PRICE_PER_KG,
        p.PRICE_PER_KG AS CURRENT_PRICE_PER_KG,

        CASE
            WHEN c.CURRENT_LATITUDE IS NULL
              OR c.CURRENT_LONGITUDE IS NULL
            THEN NULL
            ELSE
                6371 * 2 * ASIN(
                    SQRT(
                        LEAST(
                            1,
                            POWER(SIN(RADIANS(m.LATITUDE - c.CURRENT_LATITUDE) / 2), 2)
                            + COS(RADIANS(c.CURRENT_LATITUDE))
                            * COS(RADIANS(m.LATITUDE))
                            * POWER(SIN(RADIANS(m.LONGITUDE - c.CURRENT_LONGITUDE) / 2), 2)
                        )
                    )
                )
        END AS DISTANCE_TO_MARKET_KM

    FROM container_risk c
    CROSS JOIN {{ ref('market_destinations') }} m
    LEFT JOIN {{ ref('commodity_prices') }} p
        ON LOWER(TRIM(c.COMMODITY)) = LOWER(TRIM(p.COMMODITY))
),

arbitrage_calculation AS (
    SELECT
        *,
        CASE
            WHEN SPEED_KMH > 0
            THEN DISTANCE_TO_MARKET_KM / SPEED_KMH
            ELSE NULL
        END AS ESTIMATED_TRAVEL_HOURS,

        CASE
            WHEN MARKET_PRICE_PER_KG > CURRENT_PRICE_PER_KG
            THEN QUANTITY_KG * (MARKET_PRICE_PER_KG - CURRENT_PRICE_PER_KG)
            ELSE 0
        END AS POTENTIAL_GROSS_PRICE_UPLIFT

    FROM market_distances
)

SELECT
    CONTAINER_ID,
    ROUTE_ID,
    COMMODITY,
    QUANTITY_KG,
    EVENT_TIMESTAMP,
    TEMPERATURE,
    HUMIDITY,
    VIBRATION,

    SPOILAGE_RISK_STATUS,
    ESTIMATED_TIME_TO_SPOIL_HOURS,

    TRANSPORT_MODE,
    CURRENT_LATITUDE,
    CURRENT_LONGITUDE,
    SPEED_KMH,
    LOCATION_TIMESTAMP,

    MARKET_ID,
    MARKET_NAME,
    MARKET_PRICE_PER_KG,
    CURRENT_PRICE_PER_KG,
    DISTANCE_TO_MARKET_KM,
    ESTIMATED_TRAVEL_HOURS,
    POTENTIAL_GROSS_PRICE_UPLIFT,

    CASE
        WHEN CURRENT_LATITUDE IS NULL
            THEN 'LOCATION_UNAVAILABLE'
        WHEN SPEED_KMH IS NULL OR SPEED_KMH <= 0
            THEN 'SPEED_UNAVAILABLE'
        WHEN DISTANCE_TO_MARKET_KM IS NULL
            THEN 'DISTANCE_UNAVAILABLE'
        WHEN ESTIMATED_TRAVEL_HOURS > ESTIMATED_TIME_TO_SPOIL_HOURS
            THEN 'TRAVEL_TIME_TOO_HIGH'
        WHEN MARKET_PRICE_PER_KG > CURRENT_PRICE_PER_KG
            THEN 'CONSIDER_REROUTE'
        ELSE 'NO_PRICE_ADVANTAGE'
    END AS REROUTE_RECOMMENDATION

FROM arbitrage_calculation
