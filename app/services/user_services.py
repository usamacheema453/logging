from app.core.logger import logger

def create_user(name: str, email: str):
    logger.debug(f"Creating user with name={name}", email={email})

    if '@' not in email:
        logger.warning("Invalid email address")
        raise Exception("invalid email")
    
    return {
        "name": name,
        "email": email,
        "status": "created"
    }