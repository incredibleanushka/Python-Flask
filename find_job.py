import json
from database.cosmos_db import cosmos_db_jd
from helper.jd_parsed_helper import jd_parsed_helper
from helper.vector_candidate_search_helper import vector_candidate_search_helper
from flask import jsonify, request, make_response
from flask_restful import Resource
from helper.api_authentication_helper import token_required

class find_job(Resource):
        @token_required
        def post(self):
            job_id = request.json.get("job_id")
            if job_id is None or job_id == " ":
                return make_response(jsonify({"message": "Data Found", "data": []}),404)
            else:
                job_response  = cosmos_db_jd("").find_item_in_cosmos(id=job_id)
                if job_response == []:
                    result,_ = jd_parsed_helper().get_parsedinfo(job_id=job_id)
                    result = json.loads(result)
                    result1 = result.get('parsedInformation')
                    cosmos_db_jd(result1).move_to_cosmos()
                    job_response = result1
                return make_response(jsonify({"message": "Data Found", "data": job_response}),200)
