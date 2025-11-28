from flask import Flask, render_template_string, request
import sqlite3
from pathlib import Path

app = Flask(__name__)

DB_PATH = Path(r"C:\Users\91623\DAB111_GroupProject\database\app.db")

HTML = '''
<h1>Earthquake Database</h1>

<form method="get">
    Search by Place:
    <input type="text" name="place" placeholder="Enter place">
    <input type="submit" value="Search">
</form>

<br>

<table border=1>
<tr>
    <th>Time</th>
    <th>Latitude</th>
    <th>Longitude</th>
    <th>Depth</th>
    <th>Magnitude</th>
    <th>Place</th>
</tr>
{% for row in data %}
<tr>
<td>{{row[0]}}</td>
<td>{{row[1]}}</td>
<td>{{row[2]}}</td>
<td>{{row[3]}}</td>
<td>{{row[4]}}</td>
<td>{{row[5]}}</td>
</tr>
{% endfor %}
</table>
'''

@app.route("/", methods=["GET"])
def home():
    place = request.args.get("place")

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    if place:
        cur.execute("""
            SELECT time, latitude, longitude, depth, mag, place
            FROM earthquakes
            WHERE place LIKE ?
            LIMIT 50
        """, ('%' + place + '%',))
    else:
        cur.execute("""
            SELECT time, latitude, longitude, depth, mag, place
            FROM earthquakes
            LIMIT 50
        """)

    data = cur.fetchall()
    conn.close()

    return render_template_string(HTML, data=data)

if __name__ == "__main__":
    app.run(debug=True)
