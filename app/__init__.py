from flask import Flask, jsonify, request

from . import engine, i18n, llm


def build_meta(lang):
    t = i18n.L[lang]
    fields = []
    for key, spec in engine.FIELD_SPECS.items():
        field = {"key": key, "type": spec["type"], "label": t["fields"][key]}
        if spec["type"] == "choice":
            field["options"] = [{"value": o, "label": t["values"][o]} for o in spec["options"]]
        elif spec["type"] == "bool":
            field["options"] = [{"value": "true", "label": t["values"]["true"]},
                                {"value": "false", "label": t["values"]["false"]}]
        fields.append(field)
    return {
        "lang": lang,
        "languages": [{"code": c, "label": n} for c, n in i18n.LANG_NAMES.items()],
        "fields": fields,
        "ui": t["ui"],
        "ai_enabled": llm.watsonx_configured(),
    }


def create_app():
    app = Flask(__name__, static_folder="static", static_url_path="")

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    @app.get("/api/health")
    def health():
        return jsonify(status="ok", schemes=len(engine.load_schemes()))

    @app.get("/api/meta")
    def meta():
        return jsonify(build_meta(i18n.normalize_lang(request.args.get("lang"))))

    @app.post("/api/check")
    def check():
        body = request.get_json(silent=True) or {}
        lang = i18n.normalize_lang(body.get("lang"))
        return jsonify(engine.check_eligibility(body.get("profile"), lang))

    @app.post("/api/explain")
    def explain():
        body = request.get_json(silent=True) or {}
        lang = i18n.normalize_lang(body.get("lang"))
        scheme_id = body.get("scheme_id")
        if not engine.get_scheme(scheme_id):
            return jsonify(error="unknown scheme_id"), 404
        result = engine.check_eligibility(body.get("profile"), lang)
        for bucket in ("eligible", "maybe", "not_eligible"):
            for s in result[bucket]:
                if s["id"] == scheme_id:
                    return jsonify(llm.explain(s, lang))
        return jsonify(error="unknown scheme_id"), 404

    return app
