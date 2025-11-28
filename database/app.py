
from flask import Flask, render_template_string
import sqlite3

app = Flask(__name__)
DB_PATH = "../database/app.db"

HTML = '''
<h1>Earthquake Database</h1>
<table border=1>
<tr><th>Time</th><th>Lat</th><th>Lon</th><th>Depth</th><th>Mag</th><th>Place</th></tr>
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

@app.route("/")
def home():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT time, latitude, longitude, depth, mag, place FROM earthquakes LIMIT 50")
    data = cur.fetchall()
    conn.close()
    return render_template_string(HTML, data=data)

if __name__ == "__main__":
    app.run(debug=True)
