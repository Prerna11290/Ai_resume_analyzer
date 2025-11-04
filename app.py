from flask import Flask, render_template, request
from models.resume_parser import extract_text
from models.skill_matcher import match_skills
import os, json

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    resume_file = request.files['resume']
    job_desc = request.form['job_desc']

    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    filepath = os.path.join(UPLOAD_FOLDER, resume_file.filename)
    resume_file.save(filepath)

    resume_text = extract_text(filepath)
    score, matched, missing = match_skills(resume_text, job_desc)

    chart_data = {
        "labels": ["Matched Skills", "Missing Skills"],
        "values": [len(matched), len(missing)]
    }

    return render_template('index.html', score=score, matched=matched,
                           missing=missing, chart_data=json.dumps(chart_data))

if __name__ == '__main__':
    app.run(debug=True)
