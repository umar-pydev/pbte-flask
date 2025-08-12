from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/pbte_result", methods=["GET"])
def get_courses():
    url = "https://pbte.edu.pk/result.aspx"

    try:
        # HTML fetch karo
        resp = requests.get(url)
        resp.raise_for_status()

        # Parse karo
        soup = BeautifulSoup(resp.text, "html.parser")

        # Select element find karo
        select_tag = soup.find("select", id="cmbcat")
        if not select_tag:
            return jsonify({"error": "Course dropdown not found"}), 404

        courses_dict = {opt["value"]: opt.get_text(strip=True) for opt in select_tag.find_all("option")}
        courses_list = list(courses_dict.values())

        # Extra info
        result_status = "Your result has been announced!" if any("DAE" in c for c in courses_list) else "Your Result is NOT announced yet!"

        return jsonify({
            "courses_dict": courses_dict,
            "courses_list": courses_list,
            "total_courses": len(courses_list),
            "result_status": result_status
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run()
