"""Local-first specialist agent adapter. No hosted model or external AI API required."""
from flask import jsonify, request
from native_ai_core import analyze_game_task


def register_agent_bridge(app, agent_id, display_name, persona):
    @app.get("/api/agent/health")
    def ultima_agent_health():
        return jsonify(agent_id=agent_id, name=display_name, status="ready",
                       provider="astralis-native", external_ai_required=False,
                       actions="analysis_and_design_only"), 200

    @app.post("/api/agent/analyze")
    def ultima_agent_analyze():
        data = request.get_json(silent=True) or {}
        task = str(data.get("task") or "").strip()
        if not task:
            return jsonify(error="task_required"), 400
        if len(task) > 8000:
            return jsonify(error="task_too_large"), 413
        result = analyze_game_task(task, persona=persona)
        return jsonify(agent_id=agent_id, name=display_name, answer=result["answer"],
                       provider="astralis-native", model="native-game-architecture-v1",
                       actions_executed=[], external_ai_required=False), 200
