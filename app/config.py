class Config:
    """
    Holds configuration values for the app in one place, instead of
    scattering settings across route files.
    """

    # Used by Flask to securely sign session data.
    # In a real production app this would come from an environment
    # variable, not be hardcoded — fine for a student project.
    SECRET_KEY = "dev-secret-key-change-this"

    # Enables Flask's debug mode: auto-reloads the server on code
    # changes and shows detailed error pages. Turn this off before
    # a real deployment (not needed for this project).
    DEBUG = True
