from datetime import datetime


def success_response(data):

    return {

        "success": True,

        "timestamp": datetime.now().isoformat(),

        "data": data

    }


def error_response(message):

    return {

        "success": False,

        "timestamp": datetime.now().isoformat(),

        "error": message

    }