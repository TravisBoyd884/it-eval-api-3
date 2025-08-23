import functools
import re
from datetime import datetime

import plotly.graph_objs as go
import plotly.offline as pyo
import requests
from flask import (
    Blueprint,
    current_app,
    flash,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from weatherboyd.db import get_db

bp = Blueprint("weather", __name__, url_prefix="/")


def parse_place(raw: str):
    # takes city, st
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if len(parts) < 2:
        return None, None

    city = parts[0]
    state = parts[1].upper()

    return city, state


@bp.route("/", methods=("GET", "POST"))
def index():
    if request.method == "POST":
        db = get_db()
        error = None
        city = request.form["city"]
        key = current_app.config["OPEN_WEATHERMAP_KEY"]
        raw_city = request.form.get("city", "").strip()
        if not raw_city:
            flash("Please enter a city (e.g., “Detroit, MI, US” or “Paris, FR”).")
            return render_template("index.html")

        city, state = parse_place(raw_city)
        if not city:
            flash("Please enter a valid city.")
            return render_template("index.html")

        key = current_app.config["OPEN_WEATHERMAP_KEY"]

        try:
            geo_resp = requests.get(
                f"http://api.openweathermap.org/geo/1.0/direct?q={city},{state},{"US"}&limit=5&appid={key}"
            )
            geo_resp.raise_for_status()
        except requests.RequestException:
            flash("Could not reach geocoding service. Please try again.")
            return render_template("index.html")

        geocode = geo_resp.json()

        if not geocode:
            flash("No matching city found. Please check spelling or try another place.")
            return render_template("index.html")

        info = geocode[0]

        try:
            weather_info_response = requests.get(
                f"https://api.openweathermap.org/data/3.0/onecall?lat={info["lat"]}&lon={info["lon"]}&appid={key}&units=imperial"
            )

        except requests.RequestException:
            flash("Could not reach the weather service. Try again.")
            return render_template("index.html")
        except (KeyError, ValueError, TypeError):
            flash("Unexpected response from the weather service.")
            return render_template("index.html")

        data = weather_info_response.json()

        temp = data["current"]["temp"]
        hourly = data["current"]["temp"]
        unix_time = data["current"]["dt"]
        icon_code = data["current"]["weather"][0]["icon"]
        icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        hourly_weather = []
        hours = []
        temps = []
        humidities = []
        clouds = []
        pop = []
        for hour_data in data["hourly"][:24]:
            dt = datetime.fromtimestamp(hour_data["dt"])
            time_str = dt.strftime("%I:%M %p")  # 12-hour format
            temp = round(hour_data["temp"])
            description = hour_data["weather"][0]["description"].title()
            icon = hour_data["weather"][0]["icon"]
            icon_url = f"https://openweathermap.org/img/wn/{icon}@2x.png"
            hours.append(dt.strftime("%I %p"))
            temps.append(hour_data["temp"])
            humidities.append(hour_data["humidity"])
            clouds.append(hour_data["clouds"])
            pop.append(hour_data.get("pop", 0) * 100)

            hourly_weather.append(
                {
                    "time": time_str,
                    "temp": temp,
                    "description": description,
                    "icon_url": icon_url,
                }
            )

        local_time = datetime.fromtimestamp(unix_time)
        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=hours,
                y=temps,
                mode="lines+markers",
                name="Temp (°F)",
                line=dict(color="#ffde7a", width=3),
                marker=dict(color="#ffde7a", size=8),
            )
        )
        fig.add_trace(go.Bar(x=hours, y=humidities, name="Humidity (%)", opacity=0.5))
        fig.add_trace(
            go.Bar(
                x=hours,
                y=clouds,
                name="Clouds (%)",
                opacity=0.3,
                marker=dict(color="#16bcd8"),
            )
        )
        fig.add_trace(go.Bar(x=hours, y=pop, name="Precipitation (%)", opacity=0.5))

        fig.update_layout(
            title=f"",
            xaxis_title="Time",
            yaxis_title="Value",
            barmode="overlay",
            template="plotly_white",
        )

        graph_div = pyo.plot(
            fig, include_plotlyjs=False, output_type="div", config={"responsive": True}
        )
        weekly = []
        for day_data in data["daily"][:7]:  # next 7 days
            dt = datetime.fromtimestamp(day_data["dt"])
            temp = round(day_data["temp"]["day"])
            icon = day_data["weather"][0]["icon"]
            icon_url = f"https://openweathermap.org/img/wn/{icon}@2x.png"
            weekly.append({"date": dt, "temp": temp, "icon_url": icon_url})

        unsplash_key = current_app.config.get("UNSPLASH_ACCESS_KEY")

        weather_main = data["current"]["weather"][0]["main"]
        weather_desc = data["current"]["weather"][0]["description"]
        country_code = info.get("country")

        hero_image = fetch_unsplash_weather_image(
            city=city,
            country_code=country_code,
            weather_main=weather_main,
            weather_desc=weather_desc,
            access_key=unsplash_key,
        )

        if error is None:
            return render_template(
                "/weather.html",
                city=raw_city,
                geocode=info,
                temp=temp,
                local_time=local_time.strftime("%Y-%m-%d %I:%M:%S %p"),
                icon_url=icon_url,
                hourly=hourly_weather,
                graph_div=graph_div,
                weekly=weekly,
                hero_image=hero_image,
            )

        flash(error)
    return render_template("/index.html")


def _weather_terms(main: str, desc: str) -> str:
    mapping = {
        "Thunderstorm": "thunderstorm lightning",
        "Drizzle": "light rain drizzle",
        "Rain": "rain rainy",
        "Snow": "snow snowy",
        "Mist": "mist fog",
        "Smoke": "smoky haze",
        "Haze": "haze",
        "Dust": "dusty",
        "Fog": "fog foggy",
        "Sand": "sandstorm",
        "Ash": "volcanic ash",
        "Squall": "wind squall",
        "Tornado": "tornado storm",
        "Clear": "clear sky sunshine",
        "Clouds": "cloudy overcast",
    }
    return mapping.get(main, desc or "").strip()


def fetch_unsplash_weather_image(
    city: str,
    country_code: str | None,
    weather_main: str,
    weather_desc: str,
    access_key: str,
):
    if not access_key:
        return None

    terms = _weather_terms(weather_main, weather_desc)
    q_city = city if not country_code else f"{city} {country_code}"
    query = f"{q_city} {terms}".strip()

    try:
        r = requests.get(
            "https://api.unsplash.com/search/photos",
            params={
                "query": query,
                "per_page": 1,
                "orientation": "landscape",
                "order_by": "relevant",
                "content_filter": "high",
            },
            headers={
                "Accept-Version": "v1",
                "Authorization": f"Client-ID {access_key}",
            },
            timeout=10,
        )
        r.raise_for_status()
        results = r.json().get("results", [])
        if not results:
            # just find a random city skyline if no result
            r2 = requests.get(
                "https://api.unsplash.com/search/photos",
                params={
                    "query": f"{q_city} skyline",
                    "per_page": 1,
                    "orientation": "landscape",
                    "order_by": "relevant",
                    "content_filter": "high",
                },
                headers={
                    "Accept-Version": "v1",
                    "Authorization": f"Client-ID {access_key}",
                },
                timeout=10,
            )
            r2.raise_for_status()
            results = r2.json().get("results", [])

        if not results:
            return None

        p = results[0]
        return {
            "url": p["urls"]["regular"],
            "alt": p.get("alt_description") or f"{city} {terms}".strip(),
            "author": p["user"]["name"],
            "author_link": p["user"]["links"]["html"],
            "photo_link": p["links"]["html"],
        }
    except requests.RequestException:
        return None
