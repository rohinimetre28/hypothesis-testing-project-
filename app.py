from flask import Flask, request, render_template_string
from scipy import stats

app = Flask(__name__)

HTML = """
<h1>Hypothesis Testing Calculator</h1>
<p>Enter sample values separated by commas.</p>

<form method="POST">
<input name="data" placeholder="10,12,14,15,16" required>
<input name="mean" type="number" step="any"
placeholder="Enter hypothesized mean" required>
<button type="submit">Calculate</button>
</form>

{% if result %}
<h2>Results</h2>
<p>Sample Mean: {{ mean }}</p>
<p>T Statistic: {{ t }}</p>
<p>P Value: {{ p }}</p>
<h3>{{ result }}</h3>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    mean = t = p = None

    if request.method == "POST":
        try:
            data = [float(x.strip()) for x in
                    request.form["data"].split(",")]
            hypothesized_mean = float(request.form["mean"])

            if len(data) < 2:
                raise ValueError("Enter at least two values")

            t, p = stats.ttest_1samp(data, hypothesized_mean)
            mean = round(sum(data) / len(data), 3)

            result = ("Reject Null Hypothesis"
                      if p < 0.05
                      else "Fail to Reject Null Hypothesis")

            t = round(float(t), 4)
            p = round(float(p), 4)

        except Exception:
            result = "Please enter valid sample data."

    return render_template_string(
        HTML, result=result, mean=mean, t=t, p=p
    )

if __name__ == "__main__":
    app.run()
