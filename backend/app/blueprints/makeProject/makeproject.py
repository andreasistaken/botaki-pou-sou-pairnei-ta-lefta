from flask import jsonify, Blueprint, request
from sqlalchemy.exc import SQLAlchemyError

from backend.app.extensions import db   # for later
from backend.app.models import Project  # too

from backend.app.blueprints.makeProject.utils.links import normalize_github_link, repo_exists

makeProject_bp = Blueprint("makeProject_bp", __name__)
    
@makeProject_bp.route('/make-project', methods=['POST'])
def makeProject():
    data = request.get_json(silent=True) or {}
     
    name = [data.get("name"), "name"]
    deadline = [data.get("deadline"), "deadline"] #TO-DO
    description = [data.get("description"), "description"] #almost
    repo = [data.get("repo"), "Github repository"] #done
    amount = [data.get("amount"), "amount"] #done -ish

    fields = [name, deadline, description, repo, amount] 


    missing = []
    is_missing = False
    for field in fields:
        if field[0] is None:
            missing.append(field[1])
            is_missing = True

    if is_missing:
        return jsonify({"ok": False,
                        "error": "missing fields",
                        "success-message": None,
                        "missing-fields": [field for field in missing]
                        }), 400

    repo[0], err = normalize_github_link(repo[0])
    if err:
        return jsonify({"ok": False, 
                        "error": "invalid github format",
                        "success-message": None
                        }), 400

    exists, code = repo_exists(repo[0])
    if not exists:
        return jsonify({"ok": False,
                        "error": "no repository found",
                        "success-message": None
                        }), code
    
    if not exists and code == "connection error":
        return jsonify({"ok": False,
                        "error": "no repository found, connection error",
                        "success-message": None
                        }), 13 #connection error
    
    if int(amount) < 0:
        return jsonify({"ok": False,
                        "error": "amount is negative",
                        "success-message": None    
                    }), 400

    if int(amount) == 0:
        return jsonify({"ok": False,
                        "error": "amount is zero",
                        "success-message": None    
                    }), 400


    if len(description) <= 200:
        return jsonify({"ok": False, 
                        "error": "description too short",
                        "success-message": None
                    }), 400



    ... # not done yet

    project = Project(name_db=name,
                      deadline_db=deadline,
                      description_db=description,
                      githubRepo_db=repo,
                      amount_db=amount
                     )

    try:
        db.session.add(project)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"ok": False,
                        "error": "database failure",
                        "success-message": None
                        }), 400
    
    return jsonify({"ok": True,
                    "error": None,
                    "success-message": "project created"
                    }), 200 