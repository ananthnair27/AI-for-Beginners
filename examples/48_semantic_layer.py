"""A small semantic layer: each number is defined once, and code builds the SQL.

An LLM would only choose the metric, the grouping and the filter. It never
writes SQL here. Compare the totals with the "obvious" query that is wrong.

Run: python examples/48_semantic_layer.py
"""
import sqlite3

DATA = """
CREATE TABLE customers (id INTEGER PRIMARY KEY, country TEXT, is_test INTEGER);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, month TEXT, status TEXT, shipping REAL);
CREATE TABLE items (order_id INTEGER, product TEXT, price REAL);
INSERT INTO customers VALUES (1, 'Kenya', 0), (2, 'Kenya', 0), (3, 'Chile', 0), (4, 'Chile', 1);
INSERT INTO orders VALUES
  (10, 1, '2027-01', 'paid', 5), (11, 1, '2027-01', 'refunded', 5), (12, 2, '2027-01', 'paid', 5),
  (13, 3, '2027-01', 'paid', 9), (14, 4, '2027-01', 'paid', 9), (15, 3, '2027-02', 'paid', 9),
  (16, 2, '2027-02', 'paid', 5);
INSERT INTO items VALUES (10, 'lamp', 40), (10, 'bulb', 5), (10, 'cable', 5), (11, 'desk', 200),
  (12, 'lamp', 40), (13, 'desk', 200), (14, 'desk', 200), (15, 'bulb', 5), (16, 'cable', 5);
"""

# The layer itself: what each word means in this company. In real tools, this is a YAML or SQL file in Git.
ORDERS = "FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.status = 'paid' AND c.is_test = 0"
PER_ORDER = ("SELECT o.id, o.customer_id, c.country, o.month, o.shipping, "
             "(SELECT sum(price) FROM items i WHERE i.order_id = o.id) AS goods " + ORDERS)
METRICS = {
    "revenue": {"sql": "sum(goods)", "meaning": "Goods sold, without shipping, refunds and test customers",
                "also_called": ["sales", "turnover"]},
    "shipping_income": {"sql": "sum(shipping)", "meaning": "Shipping paid by customers", "also_called": []},
    "active_customers": {"sql": "count(DISTINCT customer_id)", "meaning": "Customers with a paid order",
                         "also_called": ["buyers"]},
    "average_order": {"sql": "sum(goods) / count(*)", "meaning": "Revenue per paid order", "also_called": []},
}
DIMENSIONS = {"country", "month"}


def find_metric(word):
    for name, metric in METRICS.items():
        if word == name or word in metric["also_called"]:
            return name
    raise ValueError(f"'{word}' is not defined. Defined are: {', '.join(METRICS)}")


def ask(db, metric, by=None, where=None):
    """The tool an agent gets. Everything is checked against the definitions, and values are parameters."""
    name, where = find_metric(metric), where or {}
    unknown = ({by} if by else set()) | set(where)
    if unknown - DIMENSIONS:
        raise ValueError(f"cannot group or filter by {sorted(unknown - DIMENSIONS)}. Possible: {sorted(DIMENSIONS)}")
    sql = f"SELECT {by + ', ' if by else ''}{METRICS[name]['sql']} FROM ({PER_ORDER})"
    if where:
        sql += " WHERE " + " AND ".join(f"{column} = ?" for column in where)
    if by:
        sql += f" GROUP BY {by} ORDER BY {by}"
    return db.execute(sql, list(where.values())).fetchall()


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.executescript(DATA)

    print("Revenue and shipping income in January 2027\n")
    guess = db.execute("SELECT sum(i.price), sum(o.shipping) FROM orders o JOIN items i ON i.order_id = o.id "
                       "WHERE o.month = '2027-01'").fetchone()
    january = {"month": "2027-01"}
    print(f"  plausible SQL, guessed : revenue {guess[0]:.0f}, shipping {guess[1]:.0f}")
    print(f"  through the layer      : revenue {ask(db, 'revenue', where=january)[0][0]:.0f}, "
          f"shipping {ask(db, 'shipping_income', where=january)[0][0]:.0f}")
    print("  the guess counts a refund and a test customer, and shipping once per item\n")

    print("The same metric under another name, by country:", ask(db, "sales", by="country"))
    print("Active customers by month:", ask(db, "active_customers", by="month"),
          "both months together:", ask(db, "active_customers")[0][0], "(you can't add them up)")
    per_country = [value for _, value in ask(db, "average_order", by="country")]
    print(f"Average order: {ask(db, 'average_order')[0][0]:.2f}, "
          f"and the average of the countries' averages: {sum(per_country) / len(per_country):.2f}\n")

    for question in (("profit", None), ("revenue", "salesperson")):
        try:
            ask(db, *question)
        except ValueError as error:
            print(f"ask{question}: {error}")
