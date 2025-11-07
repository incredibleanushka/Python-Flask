from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.identify_gaps_overlaps_helper import identify_gaps_overlaps_helper
from helper.doc_converter_helper import doc_converter
from helper.api_authentication_helper import token_required

class identify_gaps_overlaps(Resource):

    @token_required    
    def post(self):
        try:
            resume_file = request.files.get('file')
            resume_content = request.form.get('resume_content')
           
            if resume_file and resume_file.filename != "":
                txt_resume = doc_converter(resume_file)
            elif resume_content:
                txt_resume = resume_content
            else:
                return make_response(jsonify({"error": "Invalid input. 'Resume file' or 'text resume' is required.","status_code":400}), 400)
            result = identify_gaps_overlaps_helper(txt_resume)
            return make_response(jsonify(result), result.get("status_code", 200))

        except Exception as e:
            return make_response(jsonify({"error": str(e),"status_code":500}), 500)
