import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse

DATA = [
    {"ticker": "HDFCBANK", "company": "HDFC Bank", "sector": "Financials", "pe": 18.2, "roe": 16.7, "debt_to_equity": 0.9, "profit_growth_3y": 13.1, "score": 71.3},
    {"ticker": "SUNPHARMA", "company": "Sun Pharma", "sector": "Pharma", "pe": 31.4, "roe": 15.3, "debt_to_equity": 0.07, "profit_growth_3y": 17.5, "score": 79.4},
    {"ticker": "TATACHEM", "company": "Tata Chemicals", "sector": "Speciality Chemicals", "pe": 14.1, "roe": 12.8, "debt_to_equity": 0.21, "profit_growth_3y": 9.8, "score": 66.1},
    {"ticker": "MARUTI", "company": "Maruti Suzuki", "sector": "Consumer Discretionary", "pe": 28.3, "roe": 14.9, "debt_to_equity": 0.01, "profit_growth_3y": 21.4, "score": 82.2},
    {"ticker": "SIEMENS", "company": "Siemens India", "sector": "Industrials", "pe": 62.7, "roe": 20.1, "debt_to_equity": 0.0, "profit_growth_3y": 23.5, "score": 88.8},
    {"ticker": "ONGC", "company": "ONGC", "sector": "Energy", "pe": 7.6, "roe": 14.2, "debt_to_equity": 0.34, "profit_growth_3y": 8.6, "score": 63.4},
    {"ticker": "ICICIPRULI", "company": "ICICI Prudential Life", "sector": "Insurance", "pe": 71.3, "roe": 12.1, "debt_to_equity": 0.0, "profit_growth_3y": 13.6, "score": 69.0},
]

HTML = """
<!doctype html>
<html>
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>Fundamental Stock Screener Prototype</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 24px; background:#f7f9fc; color:#1f2937; }
    h1 { margin-bottom: 8px; }
    .card { background: white; border-radius: 10px; padding: 16px; margin-bottom: 16px; box-shadow: 0 1px 2px rgba(0,0,0,.08); }
    .filters { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
    label { font-size: 12px; color:#475569; }
    input, select { width: 100%; padding: 8px; margin-top: 4px; }
    table { width: 100%; border-collapse: collapse; }
    th, td { border-bottom: 1px solid #e5e7eb; padding: 8px; text-align:left; font-size: 14px; }
    th { background:#f1f5f9; }
  </style>
</head>
<body>
  <h1>📊 Fundamental Stock Screener</h1>
  <p>Free prototype focused on sector-based fundamental filtering.</p>

  <div class=\"card\">
    <div class=\"filters\">
      <div>
        <label>Sector</label>
        <select id=\"sector\"><option value=\"All\">All</option></select>
      </div>
      <div>
        <label>Max P/E</label>
        <input id=\"pe\" type=\"number\" step=\"0.1\" value=\"35\" />
      </div>
      <div>
        <label>Min ROE (%)</label>
        <input id=\"roe\" type=\"number\" step=\"0.1\" value=\"12\" />
      </div>
      <div>
        <label>Max Debt/Equity</label>
        <input id=\"de\" type=\"number\" step=\"0.01\" value=\"0.8\" />
      </div>
    </div>
  </div>

  <div class=\"card\">
    <h3>Results</h3>
    <table>
      <thead>
        <tr>
          <th>Ticker</th><th>Company</th><th>Sector</th><th>P/E</th><th>ROE</th><th>D/E</th><th>Profit Growth 3Y</th><th>Score</th>
        </tr>
      </thead>
      <tbody id=\"rows\"></tbody>
    </table>
  </div>

<script>
const data = __DATA__;
const sectorEl = document.getElementById('sector');
const peEl = document.getElementById('pe');
const roeEl = document.getElementById('roe');
const deEl = document.getElementById('de');
const rowsEl = document.getElementById('rows');

[...new Set(data.map(x => x.sector))].sort().forEach(s => {
  const option = document.createElement('option');
  option.value = s; option.textContent = s;
  sectorEl.appendChild(option);
});

function render() {
  const sector = sectorEl.value;
  const pe = parseFloat(peEl.value);
  const roe = parseFloat(roeEl.value);
  const de = parseFloat(deEl.value);

  const filtered = data
    .filter(x => (sector === 'All' || x.sector === sector) && x.pe <= pe && x.roe >= roe && x.debt_to_equity <= de)
    .sort((a,b) => b.score - a.score);

  rowsEl.innerHTML = '';
  filtered.forEach(x => {
    const row = document.createElement('tr');
    row.innerHTML = `<td>${x.ticker}</td><td>${x.company}</td><td>${x.sector}</td><td>${x.pe}</td><td>${x.roe}</td><td>${x.debt_to_equity}</td><td>${x.profit_growth_3y}%</td><td>${x.score}</td>`;
    rowsEl.appendChild(row);
  });
}

[sectorEl, peEl, roeEl, deEl].forEach(el => el.addEventListener('input', render));
render();
</script>
</body>
</html>
"""


class ScreenerHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlparse(self.path).path

        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if path == "/health":
            body = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        if path not in ["/", "/index.html"]:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Not found. Open / or /index.html")
            return

        page = HTML.replace("__DATA__", json.dumps(DATA))
        encoded = page.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)


def main() -> None:
    server = HTTPServer(("0.0.0.0", 8000), ScreenerHandler)
    print("Serving prototype at http://0.0.0.0:8000")
    server.serve_forever()


if __name__ == "__main__":
    main()
