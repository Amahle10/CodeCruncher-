from flask import Flask, jsonify

app = Flask(__name__)

txt_file_path = "./word3.txt"


def parse_value(value):

    value = value.strip().upper()

    if "M" in value:
        return float(value.replace("M", "")) * 1_000_000

    if "K" in value:
        return float(value.replace("K", "")) * 1_000

    return float(value)


def growth(start, current):

    change = current - start
    percent = (change / start) * 100 if start != 0 else 0

    return change, percent


@app.route("/data")
def get_data():

    with open(txt_file_path, "r") as file:
        raw_data = file.read().strip()

    entities = raw_data.split("\n\n")

    output = []

    for entity in entities:

        lines = entity.split("\n")

        data = {}

        for line in lines:

            if ":" in line:
                key, value = line.split(":", 1)
                data[key.strip()] = value.strip()

        emp_start, emp_current = data[
            "Employees (start → current)"
        ].split("→")

        mkt_start, mkt_current = data[
            "Market value (historical → current)"
        ].split("→")

        emp_start = int(emp_start.strip())
        emp_current = int(emp_current.strip())

        mkt_start = parse_value(mkt_start)
        mkt_current = parse_value(mkt_current)

        emp_change, emp_pct = growth(
            emp_start,
            emp_current
        )

        mkt_change, mkt_pct = growth(
            mkt_start,
            mkt_current
        )

        output.append({
            "name": data["Entity"],
            "years": int(data["Years in operation"]),

            "employee_start": emp_start,
            "employee_current": emp_current,
            "employee_growth": emp_change,
            "employee_growth_pct": emp_pct,

            "market_start": mkt_start,
            "market_current": mkt_current,
            "market_growth": mkt_change,
            "market_growth_pct": mkt_pct
        })

    return jsonify(output)


if __name__ == "__main__":
    app.run(debug=True)