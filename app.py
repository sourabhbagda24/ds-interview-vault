import re
from flask import Flask, render_template, request

app = Flask(__name__)

def parse_questions_file(filepath="questions.txt"):
    questions_data = {}
    current_company = None
    current_role = None
    current_year = None
    current_question = None # To store the question before its answer

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            company_match = re.match(r"## \d+\. (.+)", line)
            if company_match:
                current_company = company_match.group(1).strip()
                questions_data[current_company] = {}
                current_role = None
                current_year = None
                current_question = None
                continue

            role_match = re.match(r"### (.+)", line)
            if role_match and current_company:
                current_role = role_match.group(1).strip()
                questions_data[current_company][current_role] = {}
                current_year = None
                current_question = None
                continue

            year_match = re.match(r"#### (\d{4}) (.+)", line)
            if year_match and current_company and current_role:
                current_year = year_match.group(0)[len("#### "):].strip() # Capture the full year and description
                questions_data[current_company][current_role][current_year] = []
                current_question = None
                continue

            if line.startswith("- ") and current_company and current_role and current_year:
                current_question = line[2:].strip()
                # Initialize with question, answer will be added in next line
                questions_data[current_company][current_role][current_year].append({
                    "question": current_question,
                    "answer": "" # Placeholder for the answer
                })
                continue
            
            if line.startswith("Answer:") and current_company and current_role and current_year and current_question:
                answer = line[len("Answer:"):].strip()
                # Find the last added question and update its answer
                if questions_data[current_company][current_role][current_year]:
                    last_q_a = questions_data[current_company][current_role][current_year][-1]
                    if last_q_a["question"] == current_question:
                        last_q_a["answer"] = answer
                current_question = None # Reset after finding answer
                continue

    return questions_data


def filter_questions_data(questions_data, search_query):
    if not search_query:
        return questions_data

    filtered_data = {}
    search_query_lower = search_query.lower()

    for company_name, roles_data in questions_data.items():
        matched_roles = {}
        for role_name, years_data in roles_data.items():
            matched_years = {}
            for year, questions_list in years_data.items():
                matched_questions = []
                for qa in questions_list:
                    # Check if the search query matches any level: company, role, question, or answer
                    if (search_query_lower in company_name.lower() or
                        search_query_lower in role_name.lower() or
                        search_query_lower in qa["question"].lower() or
                        search_query_lower in qa["answer"].lower()):
                        matched_questions.append(qa)
                
                if matched_questions:
                    matched_years[year] = matched_questions
            
            if matched_years:
                matched_roles[role_name] = matched_years
        
        if matched_roles:
            filtered_data[company_name] = matched_roles
            
    return filtered_data


@app.route("/")
def home():
    search_query = request.args.get('q')
    all_questions = parse_questions_file()
    
    if search_query:
        questions_data_to_display = filter_questions_data(all_questions, search_query)
    else:
        questions_data_to_display = all_questions
        
    return render_template("index.html", questions_data=questions_data_to_display, request=request)

if __name__ == "__main__":
    app.run(debug=True)