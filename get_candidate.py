from flask import request, jsonify,make_response
from flask_restful import Resource
from database.cosmos_db import cosmos_db
from werkzeug.utils import secure_filename
import tempfile
import os
from helper.resume_parser_helper import resume_parser_helper
from helper.extract_email_helper import extract_email_helper
from helper.api_authentication_helper import token_required

from helper.extract_resume_helper import extract_resume_helper
from helper.writer_helper import writer_helper


# API to fetch the details of the candidate from the Cosmos database
# based upon the email id, eximius id, or the resume file
database_obj = cosmos_db()
resume_parser = resume_parser_helper()


"""
Below class targets to find candidate JSON from CandidateID/CandidateEmail/Resume File
"""
class get_candidate(Resource):
    """
    API for fetching candidate details based upon the input provided
    """
    @token_required
    def post(self):
        
        candidate_id = request.form.get("candidate_id")
        candidate_email = request.form.get("candidate_email")
        resume_file = request.files.get('file')

        if sum(bool(x) for x in [candidate_id, candidate_email, resume_file]) != 1:
            return make_response(jsonify({"message": "Please provide exactly one of the following: Candidate ID, Candidate Email, or Candidate Resume","status_code":400}),400)

        if candidate_id:
            status, data = database_obj.check_id_exists(id=candidate_id)
        elif candidate_email:
            status, data = database_obj.check_email_exists(email=candidate_email)
        else:  
            with tempfile.TemporaryDirectory() as temp_dir:
                temp_filepath = os.path.join(temp_dir, secure_filename(resume_file.filename))
                resume_file.save(temp_filepath)
                extracted_text, cleaned_text, parsing_time = resume_parser.extract_resume_text(temp_filepath)
                email, _ = extract_email_helper(cleaned_text)
                if email:
                    status, data = database_obj.check_email_exists(email[0])
                    if not status :
                        data, flag = extract_resume_helper(extracted_text, cleaned_text, parsing_time, resume_file).generate_data()
                        if flag:
                            writer = writer_helper(data,temp_filepath)
                            writer.ingest_raw_file()
                            writer.ingest_to_db()
                            writer.ingest_to_blob(extracted_text)
                            return make_response(jsonify(data),200)


        if status:
            return make_response(jsonify(data),200)
        else:
            return make_response(jsonify({"message": "No data exist","status_code":404}),404)
