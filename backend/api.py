def load_env():
    env = {}
    with open("sql.env", "r") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                key, value = line.strip().split("=", 1)
                env[key] = value
    return env

def respond(status, message, result = None, code = 200):
    # status: 1 for success, 0 for failure. If string, transform to int (e.g. "success" -> 1, "failure" -> 0)
    if isinstance(status, str):
        status = status.lower()
        if status == "success":
            status = 1
        elif status == "failure":
            status = 0
        else:
            raise ValueError("Invalid status string. Use 'success' or 'failure'.")

    response = {
        "status": status,
        "message": message,
        "code": code
    }
    if result is not None:
        response["result"] = result
    return response

def validate_user(username, password):
    sql = "SELECT * FROM users WHERE username = ? AND password = ?"
    params = (username, password)
    with RestServerDB(load_env()["DBName"]) as db:
        result = db.GET_SQL(sql, params)

    if result:
        return respond("success", "User validated successfully.", {"username": username})
    else:
        return respond("failure", "Invalid username or password.", code=401)



from src.server import RestServerDB