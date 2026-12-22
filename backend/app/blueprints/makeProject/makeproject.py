from flask import jsonify, Blueprint, request
from backend.app.extensions import db   # for later
from backend.app.models import Project  # too

from backend.app.blueprints.makeProject.utils.links import normalize_github_link, repo_exists

makeProject_bp = Blueprint("makeProject_bp", __name__)
    
@makeProject_bp.route('/make-project', methods=['POST'])
def makeProject():
    data = request.get_json(silent=True) or {}
     
    name = data.get("name")
    deadline = data.get("deadline")
    description = data.get("description")
    repo = data.get("repo")
    repo, err = normalize_github_link(repo)
    if err:
        return jsonify({"ok": False, 
                        "error": "Couldn't find repository",
                        "success-message": None
                        }), 400
    
    amount = data.get("amount")

    if not all([name, deadline, description, repo, amount]):
        return jsonify({"ok": False, 
                        "error": "Missing fields", 
                        "success-message": None
                        }), 400

    if not repo_exists(repo):
        return jsonify({"ok": False,
                        "error": "Couldn't find repository.",
                        "success-message": None
                        }), 400

    ...
    return jsonify({"ok": True,
                    "error": None,
                    "success-message": "Project was successfully created."
                    }), 200 