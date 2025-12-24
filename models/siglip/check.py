import transformers

def check_whether_transformers_replace_is_installed_correctly():
    # Accept both 4.53.2 and 4.55.0 versions
    return transformers.__version__ in ["4.53.2", "4.55.0"]