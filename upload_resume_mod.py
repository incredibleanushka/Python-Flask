from flask import request, jsonify,make_response
from flask_restful import Resource
from database.cosmos_db import cosmos_db
from werkzeug.utils import secure_filename
import tempfile
import os
from helper.resume_parser_helper import resume_parser_helper
from helper.writer_helper import writer_helper
from helper.extract_resume_mod_helper import extract_resume_mod_helper
from helper.api_authentication_helper import token_required

 
database_obj = cosmos_db()
resume_parser = resume_parser_helper()
 
"""
API to upload resume data to cosmos
"""
class upload_resume_mod(Resource):
    @token_required
    def post(self):
 
       
        if 'file' not in request.files:
            return make_response(jsonify({"message": 'No file part',"status_code":400}),400)
       
        resume_file = request.files['file']
 
 
        if resume_file.filename == '':
            return make_response(jsonify({"message": 'No selected file',"status_code":400}),400)
 
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_filepath = os.path.join(temp_dir, secure_filename(resume_file.filename))
            resume_file.save(temp_filepath)
 
            extracted_text, cleaned_text, parsing_time = resume_parser.extract_resume_text(temp_filepath)
            # try:
            json_response, flag = extract_resume_mod_helper(extracted_text, cleaned_text, parsing_time, resume_file).generate_data()
            if flag:
                writer = writer_helper(json_response,temp_filepath)
                writer.ingest_raw_file()
                writer.ingest_to_db_mod()
                writer.ingest_to_blob(extracted_text)
                return make_response(jsonify(json_response),200)
            # except Exception :
            #     return make_response(jsonify({"message":"Some Internal Error Occurred","status_code":500}),500)