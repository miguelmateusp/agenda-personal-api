from flask import jsonify


def ok(data=None, status=200, mensaje=None):
    body = {"exito": True}
    if mensaje is not None:
        body["mensaje"] = mensaje
    if data is not None:
        body["data"] = data
    return jsonify(body), status


def error(mensaje, status=400, errores=None):
    body = {"exito": False, "mensaje": mensaje}
    if errores:
        body["errores"] = errores
    return jsonify(body), status
