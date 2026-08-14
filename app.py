from flask import Flask, render_template, request, send_file, session
import csv
import io
import os
import shutil

from certificate_generator import generate_certificates


app = Flask(__name__, template_folder="web_templates")

app.secret_key = "certify-secret-key"


@app.route("/")
def home():

    participants = session.get("participants", [])

    return render_template(
        "index.html",
        participants=participants
    )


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

        if not reader.fieldnames:
            return "The CSV file is empty."

        if "name" not in reader.fieldnames:
            return "CSV must contain a 'name' column."

        participants = []

        for row in reader:

            name = row.get("name", "").strip()

            if name:
                participants.append(name)

        if not participants:
            return "The CSV does not contain any valid participant names."

        session["participants"] = participants

        return render_template(
            "index.html",
            participants=participants
        )

    except Exception as e:

        return f"Could not process CSV: {e}"


@app.route("/generate-certificates", methods=["POST"])
def generate():

    participants = session.get("participants", [])

    if not participants:
        return "Please upload a CSV file first."

    # Get certificate details from the form
    event_name = request.form.get(
        "event_name",
        "College Event"
    ).strip()

    description = request.form.get(
        "description",
        "for successfully participating in the event."
    ).strip()

    date = request.form.get(
        "date",
        ""
    ).strip()

    coordinator = request.form.get(
        "coordinator",
        "Event Coordinator"
    ).strip()

    president = request.form.get(
        "president",
        "Club President"
    ).strip()

    # Use defaults if fields were left empty
    if not event_name:
        event_name = "College Event"

    if not description:
        description = "for successfully participating in the event."

    if not coordinator:
        coordinator = "Event Coordinator"

    if not president:
        president = "Club President"

    try:

        output_folder = "generated_certificates"

        # Delete old certificates
        if os.path.exists(output_folder):
            shutil.rmtree(output_folder)

        # Generate certificates
        generate_certificates(
            participants,
            event_name=event_name,
            description=description,
            date=date,
            coordinator=coordinator,
            president=president
        )

        # Create ZIP
        zip_file = shutil.make_archive(
            "certificates",
            "zip",
            output_folder
        )

        return send_file(
            zip_file,
            as_attachment=True,
            download_name="certificates.zip"
        )

    except Exception as e:

        return f"Could not generate certificates: {e}"


if __name__ == "__main__":
    app.run(debug=True)