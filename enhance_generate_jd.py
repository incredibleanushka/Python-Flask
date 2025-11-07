from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.jd_generation_helper import jd_generation_helper
from helper.jd_enhancement_helper import jd_enhancement_helper,client_centric_info
import json
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required


"""
Below class generate jd as well as enhance JD based on a parameter's information provided.
"""
class enhance_generate_jd(Resource):
    """Defining the API Post method"""
    @token_required
    def post(self):
        try:
            data = request.get_json()
            job_id = data.get("job_id")
            client_name = data.get('clientName')
            

            if job_id:
                jd_detail = cosmos_db_jd("").find_item_in_cosmos(id=job_id)
                if not jd_detail:
                    return make_response(jsonify({"error": " Job id not exist", "status_code": 400}),400)
                
                job_input = jd_detail[0]
                print("Enter Enhancement")
                client_data, prompt_client = client_centric_info(job_input, client_name)
                enhanced_data, prompt_enhanced = jd_enhancement_helper(job_input, data)
                result = {
                            "message": "Success",
                            "messageList": [{"jobDescription":enhanced_data, "aboutClient":client_data}],
                            "response": "Job Description is enhanced",
                            "prompt": [prompt_client,prompt_enhanced],
                            "status_code":200
                        }
            
            else:
                job_input = data.get('jobDescription')
                if any(value == '' or value is None for value in (data.get('jobTitle'), job_input, client_name)):
                    return make_response(jsonify({"error": "Job Title, Job Description and Client Name are required input", "status_code": 400}),400)

                client_data, prompt_client = client_centric_info(job_input,client_name)
                print("Enter generate with jobTitle")
                generated_data,prompt_generated = jd_generation_helper(data)
                result = {
                        "message":"Success",
                        "messageList":[{"jobDescription":generated_data, "aboutClient":client_data}],
                        "response":"JD generated", 
                        "prompt":[prompt_client, prompt_generated],
                        "status_code":200
                    }

            return make_response(jsonify(result),200)
            
        except Exception as e:
            result = {"error":f"Internal server error:{e}", "status_code": 500}
            return make_response(jsonify(result),500)
