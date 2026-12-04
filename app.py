import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Airline Route Profitability",
    layout="wide",
)

analysis_tab, code_tab, sources_tab, help_tab = st.tabs(
    ["Route analysis", "View code", "Sources & attribution", "Theory & help"]
)

# Display the current app.py file in the second tab.
with code_tab:
    st.subheader("App source code")

    try:
        with open(__file__, encoding="utf-8") as source_file:
            st.code(source_file.read(), language="python")
    except OSError:
        st.error("The source code could not be read.")
with sources_tab:
    st.header("Sources & attribution")

    st.subheader("Traffic data")
    st.markdown(
        """
        **Bureau of Transportation Statistics — T-100 Domestic Segment**

        The app uses reported 2025 traffic data for passengers,
        available seats, departures, route distance and airlines.

        [View the BTS T-100 data](https://www.transtats.bts.gov/)
        """
    )

    st.subheader("Fuel price data")
    st.markdown(
        """
        **Bureau of Transportation Statistics — Schedule P-12(a)**

        The app calculates an airline's average scheduled domestic
        fuel price per gallon from reported fuel costs and gallons.

        [View BTS fuel cost and consumption data](
        https://www.transtats.bts.gov/fuel.asp)
        """
    )

    st.subheader("Fare model")
    st.markdown(
        """
        The app's fare regression uses coefficients described in the
        project code as being based on the DOT Consumer Airfare Report.
        The result is an estimate, not a specific airline's reported
        revenue per passenger.

        [View the DOT Domestic Airfare Consumer Report](
        https://www.transportation.gov/policy/aviation-policy/domestic-airfare-consumer-report)
        """
    )

    st.subheader("Code and tools")
    st.markdown(
        """
        This app was built with Python, Streamlit and pandas.
        Code assistance was provided by OpenAI's Codex.

        - [Streamlit documentation](https://docs.streamlit.io/)
        - [pandas documentation](https://pandas.pydata.org/docs/)
        """
    )

    st.caption(
        "Add citations here for any other code, tutorials or data "
        "sources used in the project."
    )


with help_tab:
    st.header("Theory & help")

    st.subheader("What does this app answer?")
    st.write(
        "The app explores how a route might perform financially "
        "under a set of revenue and cost assumptions. Its result "
        "is a scenario, not the airline's actual reported profit."
    )

    st.subheader("How to use the app")
    st.markdown(
        """
        1. Select a quarter, origin, destination and airline.
        2. Review the reported passengers, seats and departures.
        3. Choose the fare estimate or enter your own value.
        4. Adjust fuel, cargo revenue and other cost assumptions.
        5. Review estimated profit or loss and break-even load factor.
        """
    )

    st.subheader("Key calculations")
    st.markdown(
        """
        **Load factor** = passengers ÷ available seats

        **Estimated fuel per flight** = fixed fuel allowance
        + (route miles × gallons per mile)

        **Fuel cost per flight** = estimated gallons
        × reported average fuel price per gallon

        **Estimated passenger revenue** = passengers
        × assumed revenue per passenger

        **Estimated cargo revenue** = departures
        × assumed cargo revenue per flight

        **Estimated profit or loss** = estimated total revenue
        − estimated total costs

        **Break-even load factor** = costs remaining after cargo
        revenue ÷ (available seats × revenue per passenger)
        """
    )
    st.subheader("How fuel cost is calculated")

    st.markdown(
        """
        The app estimates fuel cost in two steps:

        **1. Estimate gallons used per flight**

        Estimated gallons = fixed fuel allowance
        + (route distance in miles × gallons per mile)

        The fixed allowance and gallons-per-mile rate are
        adjustable assumptions. They are not actual fuel-use
        measurements for the selected flight.

        For example, using a fixed allowance of 500 gallons,
        1.5 gallons per mile and a 1,000-mile route:

        **500 + (1.5 × 1,000) = 2,000 gallons per flight**

        **2. Calculate the fuel cost**

        Estimated fuel cost per flight = estimated gallons
        × average fuel price per gallon

        The fuel price comes from BTS data. The app divides the
        selected airline's total reported scheduled domestic fuel
        cost by its reported fuel gallons for the selected quarter.

        If the reported average price were $3 per gallon, the example
        would produce:

        **2,000 gallons × $3 = $6,000 per flight**

        The app multiplies the estimated cost per flight by the
        number of departures to estimate the total fuel cost for
        the selected quarter.
        """
    )

    st.caption(
        "The BTS price is an airline-wide domestic average, not "
        "the exact price paid for this route. Actual fuel use varies "
        "with aircraft type, weather, loading and flight conditions."
    )
    st.subheader("How revenue is calculated")
    st.markdown(
"""
        Total revenue has two parts: passenger revenue and
        cargo revenue. 

        **1. Revenue per passenger**

        The user chooses between two sources:

        - **Regression estimate** — a fare model using
          DOT Consumer Airfare Report data and linear regression formula for all
          four quarters of 2025

         -**The Linear Model (OLS Regression)** 
         - Y = b0 +b1X1 + b2X2 + ... + e 

         -**Our version is** 
         - Estimated fare = $192.69 + ($0.0573 x route miles) + quarter adjustment + e
         - we assume error = 0 
         - (estimated on 8,126 route-quarters, R² = 0.272)

             The quarter adjustment is:

        - $0 in Q1 (the baseline)
        - -$11.00 in Q2
        - -$15.93 in Q3
        - +$4.01 in Q4

          For example, a 1,000-mile route in Q2 gives
          $192.69 + $57.30 - $11.00 = **$238.99 per passenger**.

        - **Manual entry** — the user types their own revenue
          per passenger, if they want to test a different
          assumption.

        **2. Passenger revenue**

        Passenger revenue = reported passengers x revenue
        per passenger

        The passenger count is the airline's reported T-100
        traffic for the selected route and quarter

        **3. Cargo revenue**

        Cargo revenue = departures x cargo revenue per flight

        Cargo revenue per flight is a user assumption
        (default $1,000), because route-level cargo revenue
        is not published.

        **4. Total revenue and profit**

        Total revenue = passenger revenue + cargo revenue

        Estimated profit or loss = total revenue - total
        cost
        """
    )

        
    st.subheader("Understanding the limitations")
    st.markdown(
        """
        - The fuel price is an airline-wide domestic average, not
          the price paid for one flight.
        - Fuel consumption and other operating costs are assumptions.
        - The fare model estimates a market fare; it does not reveal
          exactly how much the airline earned on each segment.
        - Passengers may pay different fares, and some may be
          connecting from other flights.
        - The fare is a market average across all airlines, not the selected airline's actual fare.
        - Results depend on the selected inputs and do not establish
          the airline's actual route profit.
        - Cargo revenue is a user assumption, not reported data.
        - The model explains about 27% of fare variation (R-squared = 0.272), so a single route's fare can differ a lot from the estimate.

        """
    )
with analysis_tab:
    st.title("✈️ Airline Route Profitability")

    st.write(
        "Explore real U.S. route traffic and estimate profitability "
        "based on 2025 data using adjustable financial assumptions."
    )

    # Fare model coefficients estimated offline.
    FARE_INTERCEPT = 192.69
    FARE_PER_MILE = 0.0573

    FARE_QUARTER_ADJ = {
        1: 0.00,
        2: -11.00,
        3: -15.93,
        4: 4.01,
    }

    def estimate_fare(distance_miles, quarter):
        """Estimate a fare using the existing DOT fare model."""
        return (
            FARE_INTERCEPT
            + FARE_PER_MILE * distance_miles
            + FARE_QUARTER_ADJ[quarter]
        )

    st.info(
        "This app uses reported traffic data, but the financial "
        "results are estimates. Actual route revenue and costs "
        "are not available in the T-100 traffic dataset."
    )

    # ---------------------------------------------------
    # 1. Load traffic data
    # ---------------------------------------------------

    try:
        df = pd.read_csv("quarterly_passenger_segments_2025.csv")

        # Standardize column names.
        df.columns = df.columns.str.strip().str.upper()

        # Handle an alternative name for departures.
        if "DEP_PERFORMED" in df.columns:
            df = df.rename(
                columns={
                    "DEP_PERFORMED": "DEPARTURES_PERFORMED"
                }
            )

    except Exception as error:
        st.error(f"Could not read the traffic file: {error}")
        st.stop()

    required_columns = [
        "ORIGIN",
        "DEST",
        "PASSENGERS",
        "SEATS",
        "DEPARTURES_PERFORMED",
        "DISTANCE",
        "QUARTER",
        "UNIQUE_CARRIER",
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        st.error(
            "Your traffic file is missing these columns: "
            + ", ".join(missing_columns)
        )
        st.stop()

    # Convert relevant fields to numbers.
    numeric_columns = [
        "PASSENGERS",
        "SEATS",
        "DEPARTURES_PERFORMED",
        "DISTANCE",
        "QUARTER",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce",
        )

    df = df.dropna(
        subset=[
            "ORIGIN",
            "DEST",
            "UNIQUE_CARRIER",
            "PASSENGERS",
            "SEATS",
            "DEPARTURES_PERFORMED",
            "QUARTER",
        ]
    )

    df = df[
        (df["PASSENGERS"] >= 0)
        & (df["SEATS"] > 0)
        & (df["DEPARTURES_PERFORMED"] > 0)
        & (df["QUARTER"].isin([1, 2, 3, 4]))
    ].copy()

    if df.empty:
        st.error("There are no usable rows in the traffic file.")
        st.stop()

    # ---------------------------------------------------
    # 2. Select a quarter and route
    # ---------------------------------------------------

    st.sidebar.header("Time period")

    quarters = sorted(df["QUARTER"].astype(int).unique())

    quarter = st.sidebar.selectbox(
        "Select a quarter",
        quarters,
        format_func=lambda q: f"Q{q}",
    )

    st.sidebar.header("Route selection")

    # Build the origin menu from all available quarters.
    origins = sorted(df["ORIGIN"].dropna().unique())

    origin = st.sidebar.selectbox(
        "Origin airport",
        origins,
    )

    # Build the destination menu for the selected origin.
    destinations = sorted(
        df.loc[
            df["ORIGIN"] == origin,
            "DEST",
        ].dropna().unique()
    )

    destination = st.sidebar.selectbox(
        "Destination airport",
        destinations,
    )

    # Find airlines that operated the selected route.
    carriers = sorted(
        df.loc[
            (df["ORIGIN"] == origin)
            & (df["DEST"] == destination),
            "UNIQUE_CARRIER",
        ].dropna().unique()
    )

    # Use airline names from the fuel file in the menu.
    try:
        airline_lookup = pd.read_csv("T_F41SCHEDULE_P12A.csv")

        airline_lookup.columns = (
            airline_lookup.columns.str.strip().str.upper()
        )

        airline_names = (
            airline_lookup[
                ["UNIQUE_CARRIER", "CARRIER_NAME"]
            ]
            .dropna()
            .drop_duplicates(subset=["UNIQUE_CARRIER"])
            .set_index("UNIQUE_CARRIER")["CARRIER_NAME"]
            .to_dict()
        )

    except (FileNotFoundError, KeyError):
        airline_names = {}

    carrier = st.sidebar.selectbox(
        "Airline",
        carriers,
        format_func=lambda code: airline_names.get(code, code),
    )

    # Filter only after the user selects the route and quarter.
    route_data = df[
        (df["ORIGIN"] == origin)
        & (df["DEST"] == destination)
        & (df["QUARTER"] == quarter)
        & (df["UNIQUE_CARRIER"] == carrier)
    ].copy()

    if route_data.empty:
        st.warning(
            f"No traffic data is available for {carrier} on "
            f"{origin} → {destination} in Q{quarter}."
        )
        st.stop()

    passengers = route_data["PASSENGERS"].sum()
    seats = route_data["SEATS"].sum()
    departures = route_data["DEPARTURES_PERFORMED"].sum()

    load_factor = passengers / seats

    # Calculate the departure-weighted average distance.
    valid_distance = route_data[
        route_data["DISTANCE"].notna()
        & (route_data["DISTANCE"] > 0)
    ].copy()

    if valid_distance.empty:
        st.error("No valid distance is available for this route.")
        st.stop()

    distance_miles = (
        valid_distance["DISTANCE"]
        * valid_distance["DEPARTURES_PERFORMED"]
    ).sum() / valid_distance["DEPARTURES_PERFORMED"].sum()

    # ---------------------------------------------------
    # 3. Fuel-consumption assumptions
    # ---------------------------------------------------

    st.sidebar.header("Fuel consumption assumptions")

    fixed_fuel_gallons = st.sidebar.number_input(
        "Fixed fuel allowance per flight (gallons)",
        min_value=0.0,
        value=500.0,
        step=50.0,
    )

    gallons_per_mile = st.sidebar.number_input(
        "Additional fuel per mile (gallons)",
        min_value=0.0,
        value=1.5,
        step=0.1,
    )

    fuel_gallons = (
        fixed_fuel_gallons
        + distance_miles * gallons_per_mile
    )

    st.sidebar.write(
        f"Estimated fuel: **{fuel_gallons:,.0f} gallons per flight**"
    )

    st.sidebar.caption(
        f"Calculation: {fixed_fuel_gallons:,.0f} gallons + "
        f"({gallons_per_mile:.1f} gallons per mile × "
        f"{distance_miles:,.0f} miles) = "
        f"{fuel_gallons:,.0f} gallons"
    )

    st.sidebar.caption(
        "These are illustrative assumptions. Actual fuel use "
        "varies by aircraft and flight conditions."
    )

    # ---------------------------------------------------
    # 4. Revenue assumptions
    # ---------------------------------------------------

    st.sidebar.header("Revenue assumptions")

    fare_source = st.sidebar.radio(
        "Revenue per passenger source",
        ["Regression estimate", "Manual entry"],
        help=(
            "The regression estimate uses the existing DOT fare "
            "model. Manual entry lets you provide an assumption."
        ),
    )

    if fare_source == "Regression estimate":
        revenue_per_passenger = estimate_fare(
            distance_miles,
            quarter,
        )

        st.sidebar.write(
            f"Estimated fare: **${revenue_per_passenger:,.2f}**"
        )

        st.sidebar.caption(
            f"DOT fare model: $192.69 + $0.0573 × "
            f"{distance_miles:,.0f} miles + quarter adjustment "
            f"(Q{quarter})."
        )

    else:
        revenue_per_passenger = st.sidebar.number_input(
            "Revenue per passenger ($)",
            min_value=0.0,
            value=200.0,
            step=10.0,
            help=(
                "Estimated revenue attributable to this flight "
                "segment; it may differ from the full ticket price."
            ),
        )

    cargo_revenue_per_flight = st.sidebar.number_input(
        "Cargo revenue per flight ($)",
        min_value=0.0,
        value=1000.0,
        step=100.0,
    )

    # ---------------------------------------------------
    # 5. Load reported airline fuel prices
    # ---------------------------------------------------

    st.sidebar.header("Cost assumptions per flight")

    try:
        fuel_data = pd.read_csv("T_F41SCHEDULE_P12A.csv")
        fuel_data.columns = fuel_data.columns.str.strip().str.upper()

        for column in [
            "YEAR",
            "QUARTER",
            "SDOMT_GALLONS",
            "SDOMT_COST",
        ]:
            fuel_data[column] = pd.to_numeric(
                fuel_data[column],
                errors="coerce",
            )

        matching_fuel = fuel_data[
            (fuel_data["YEAR"] == 2025)
            & (fuel_data["QUARTER"] == quarter)
            & (fuel_data["UNIQUE_CARRIER"] == carrier)
        ].copy()

        matching_fuel = matching_fuel[
            (matching_fuel["SDOMT_GALLONS"] > 0)
            & (matching_fuel["SDOMT_COST"] >= 0)
        ]

        total_gallons = matching_fuel["SDOMT_GALLONS"].sum()
        total_fuel_cost = matching_fuel["SDOMT_COST"].sum()

        if total_gallons > 0:
            fuel_price = total_fuel_cost / total_gallons

            st.sidebar.write(
                f"Reported average fuel price: "
                f"**${fuel_price:.2f}/gallon**"
            )

            st.sidebar.caption(
                f"{carrier}, scheduled domestic service, "
                f"Q{quarter} 2025. This is an airline-wide average."
            )

        else:
            st.warning(
                f"No usable reported fuel data was found for "
                f"{carrier} in Q{quarter} 2025."
            )
            st.stop()

    except (FileNotFoundError, KeyError) as error:
        st.error(
            "Could not load the fuel dataset. Check that the CSV "
            f"is beside app.py. Details: {error}"
        )
        st.stop()

    crew_cost = st.sidebar.slider(
        "Crew cost per flight ($)",
        min_value=0,
        max_value=15000,
        value=3000,
        step=100,
    )

    airport_cost = st.sidebar.slider(
        "Airport and ground costs per flight ($)",
        min_value=0,
        max_value=15000,
        value=2500,
        step=100,
    )

    maintenance_cost = st.sidebar.slider(
        "Maintenance cost per flight ($)",
        min_value=0,
        max_value=15000,
        value=2000,
        step=100,
    )

    other_cost = st.sidebar.slider(
        "Other costs per flight ($)",
        min_value=0,
        max_value=15000,
        value=3000,
        step=100,
    )

    # ---------------------------------------------------
    # 6. Calculate the scenario
    # ---------------------------------------------------

    fuel_cost_per_flight = fuel_gallons * fuel_price

    total_cost_per_flight = (
        fuel_cost_per_flight
        + crew_cost
        + airport_cost
        + maintenance_cost
        + other_cost
    )

    passenger_revenue = passengers * revenue_per_passenger
    cargo_revenue = departures * cargo_revenue_per_flight

    total_revenue = passenger_revenue + cargo_revenue
    total_cost = departures * total_cost_per_flight

    estimated_profit = total_revenue - total_cost

    cost_to_cover_with_passengers = max(
        0.0,
        total_cost - cargo_revenue,
    )

    if revenue_per_passenger > 0:
        break_even_load_factor = (
            cost_to_cover_with_passengers
            / (seats * revenue_per_passenger)
        )
    else:
        break_even_load_factor = None

    # ---------------------------------------------------
    # 7. Display traffic data
    # ---------------------------------------------------

    st.subheader(f"Route: {origin} → {destination}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Passengers", f"{passengers:,.0f}")
    col2.metric("Available seats", f"{seats:,.0f}")
    col3.metric("Departures", f"{departures:,.0f}")
    col4.metric("Load factor", f"{load_factor:.1%}")

    st.caption(
        "Traffic figures are summed across matching rows for the "
        "selected route, airline and quarter. Connecting passengers "
        "may be counted on each segment they travel."
    )

    # ---------------------------------------------------
    # 8. Display financial results
    # ---------------------------------------------------

    st.subheader("Estimated financial scenario")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Estimated revenue",
        f"${total_revenue:,.0f}",
    )

    col2.metric(
        "Estimated costs",
        f"${total_cost:,.0f}",
    )

    col3.metric(
        "Estimated profit / loss",
        f"${estimated_profit:,.0f}",
    )

    if break_even_load_factor is None:
        st.write(
            "Break-even load factor cannot be calculated when "
            "revenue per passenger is zero."
        )
    else:
        st.write(
            f"**Break-even load factor:** "
            f"{break_even_load_factor:.1%}"
        )

        if break_even_load_factor > 1:
            st.warning(
                "This scenario requires more than 100% of available "
                "seats to break even. Review the fare and cost "
                "assumptions."
            )

    st.caption(
        "Break-even assumes revenue per passenger and cargo revenue "
        "stay constant as the number of passengers changes."
    )

    # ---------------------------------------------------
    # 9. Show cost breakdown
    # ---------------------------------------------------

    st.subheader("Estimated cost per flight")

    cost_breakdown = pd.DataFrame(
        {
            "Cost category": [
                "Fuel",
                "Crew",
                "Airport and ground",
                "Maintenance",
                "Other",
            ],
            "Cost ($)": [
                fuel_cost_per_flight,
                crew_cost,
                airport_cost,
                maintenance_cost,
                other_cost,
            ],
        }
    )

    st.bar_chart(
        cost_breakdown.set_index("Cost category")
    )

    with st.expander("View selected traffic rows"):
        st.dataframe(
            route_data,
            use_container_width=True,
        )

    with st.expander("How the model works"):
        st.markdown(
            """
            - **Load factor** = passengers ÷ available seats
            - **Estimated fare** = $192.69 + $0.0573 × route distance
              + quarter adjustment
            - **Passenger revenue** = passengers × revenue per passenger
            - **Cargo revenue** = departures × cargo revenue per flight
            - **Fuel cost per flight** = gallons used × price per gallon
            - **Estimated profit/loss** = total revenue − total cost
            - **Break-even load factor** = costs remaining after cargo
              revenue ÷ (available seats × revenue per passenger)
            """
        )
