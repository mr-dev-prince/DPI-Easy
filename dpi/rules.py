BLOCKED_DOMAINS = {
    "youtube.com",
    "facebook.com",
    "instagram.com",
    "netflix.com"
}

def is_blocked_domain(domain):

    cleaned_domain = domain.lower().strip(".")

    for blocked in BLOCKED_DOMAINS:
        '''
            In Real Systems, they use 
                * regex
                * threat intelligence feeds
                * reputation databases
                * ML classification
                * heuristic detection

            Instead of using ['in'] or ['==']

            But the Idea is same
        '''
        if blocked in cleaned_domain:
            return True

    return False