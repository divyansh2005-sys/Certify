from flask import Flask, render_template, request
import csv
import io

app = Flask(__name__, template_folder="web_templates")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload-csv", methods=["POST"])
def upload_csv():

    file = request.files.get("csv_file")

    if not file:
        return "No CSV file was uploaded."

    if file.filename == "":
        return "No file was selected."

    if not file.filename.lower().endswith(".csv"):
        return "Please upload a CSV file."

    try:
        content = file.read().decode("utf-8")
        csv_file = io.StringIO(content)

        reader = csv.DictReader(csv_file)

        if "name" not in reader.fieldnames:
            return "CSV must contain a 'name' column."

        participants = []

        for row in reader:

            name = row.get("name", "").strip()

            if name:
                participants.append(name)

        if not participants:
            return "The CSV does not contain any valid participant names."

        return render_template(
            "index.html",
            participants=participants
        )

    except Exception as e:
        return f"Could not process CSV: {e}"


if __name__ == "__main__":
    app.run(debug=True)