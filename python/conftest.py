from hypothesis import settings

# Shared CI runners are slow now and then; a timing deadline only adds flakes.
settings.register_profile("default", deadline=None)
settings.load_profile("default")
