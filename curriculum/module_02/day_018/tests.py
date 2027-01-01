def check(t):
    t.call("simple_returns", [[100, 110, 99]], [0.10, -0.10], "Divide each price by the one before it.")
    t.call("simple_returns", [[50.0, 50.0]], [0.0])
    t.call("simple_returns", [[100]], [], "One price gives no returns.")
