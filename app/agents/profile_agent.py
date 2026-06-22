from app.mcp_servers.applicant_db import get_applicant_context

def profile_agent(data):
    return get_applicant_context(data["applicant_id"], data)