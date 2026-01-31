def calculate_riasec_score(answers: dict) -> dict:
    """
    Calculate RIASEC score based on answers.
    For MVP, we check simple keywords or direct mapping.
    Answers format: {"q1": "Realistic", "q2": "Artistic", ...}
    """
    scores = {
        "Realistic": 0,
        "Investigative": 0,
        "Artistic": 0,
        "Social": 0,
        "Enterprising": 0,
        "Conventional": 0
    }
    
    # Simple counting for MVP
    for answer in answers.values():
        if answer in scores:
            scores[answer] += 1
            
    return scores

def map_skills_to_domain(skills: list) -> list:
    """
    Simple mapping of skills to potential domains.
    """
    # This would be more complex in a real app or use the ML layer
    domain_map = {
        "python": "Data Science",
        "react": "Web Development",
        "math": "Engineering",
        "biology": "Medicine"
    }
    
    domains = set()
    for skill in skills:
        key = skill.lower()
        if key in domain_map:
            domains.add(domain_map[key])
            
    return list(domains)
