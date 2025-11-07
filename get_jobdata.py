from flask import request, jsonify, make_response
from flask_restful import Resource
from database.cosmos_db import cosmos_db_jd
from helper.jd_parsed_helper import jd_parsed_helper
import json
from helper.get_jobdata_helper import get_jobdata_helper
from helper.api_authentication_helper import token_required


jd_parsed_obj = jd_parsed_helper()

"""
The below class aimed at returning JD structured JSON for the job_id provided as input.
"""
class get_jobdata(Resource):
    """
    defining the API in post method
    """
    @token_required
    def post(self):
        data = request.get_json()

        if "job_id" not in data:
            return make_response(jsonify({"message": "Parameter job_id is missing", "status_code": 422}), 422)

        job_id = data['job_id']

        if not job_id or job_id == "":
            return make_response(jsonify({"message": "job_id is missing", "status_code": 422}), 422)

        results = cosmos_db_jd("").find_item_in_cosmos(id=job_id)

        if not results:
            res = get_jobdata_helper(data)
            response_data = {
                "message": "Success",
                "messageList": [res] if res else [],
                "response": "Extracted job data" if res else "No data found for the JobID provided", 
                "status_code":200
            }
        else:
            if results[0]['jrInfo']['jobStatus'] == 'Active':
                response_data = {
                    "message": "Success",
                    "messageList": [results[0]],
                    "response": "Extracted job data",
                    "status_code" :200
                }
            else:
                response_data = {
                    "message": "Success",
                    "messageList": [],
                    "response": "JobID is no longer active",
                    "status_code":200
                }

        return make_response(jsonify(response_data),200)                     
                

                
