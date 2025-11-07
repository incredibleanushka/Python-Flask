from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.scorecard_generation_helper import scorecard_generation_helper
from helper.api_authentication_helper import token_required
import sys

"""
Below class is designed to generate a score card against every submission
"""
class scorecard_generation(Resource):
    """defining the API in post method"""
    @token_required
    def post(self):
        try:
            if "file" not in request.files:
                return make_response(jsonify({"error": "No file input provided.", "status_code": 422}),422)

            file1 = request.files['file']

            form_data = request.form
            jobid = form_data.get("job_id", None)
            print("jobid:",jobid)
            if jobid is None or jobid == '':
                return make_response(jsonify({"error": "JobID is missing.", "status_code": 400}),400)

            feature = 'ScoreCard'
            a = 0
            count =0
            data1 = []
            weightage_keys = ["job_title_pct", "skills_pct", "technology_pct", "tools_pct", "education_pct", "certification_pct","industry_pct"]
            for key in weightage_keys:
                if form_data.get(key) != '':
                    print(key,form_data.get(key))
                    data1.append({key:(form_data.get(key))})
                    a+=float(form_data.get(key))
                    count+=1
                else:
                    data1.append({key:-1})
            weighted_pct_resp = [{key: float("%.2f" % ((100 - a)/(7-count))) if value == -1 else float("%.2f" % float(value)) for key, value in item.items()} for item in data1]
            print("weighted_pct_resp::", weighted_pct_resp)
            weightage_pct =  [list(item.values())[0] for item in weighted_pct_resp]
            response = scorecard_generation_helper(file1, jobid, feature, weightage_pct) 
            return make_response(jsonify(response),200)

        except Exception as e:
            exception_type, _, exception_traceback = sys.exc_info()
            filename = exception_traceback.tb_frame.f_code.co_filename
            line_number = exception_traceback.tb_lineno
            print("Exception type: ", exception_type)
            print("File name: ", filename)
            print("Line number: ", line_number)
            print("An error occurredddd:", e)
            return make_response(jsonify({"error": str(e), "status_code": 500}),500)
