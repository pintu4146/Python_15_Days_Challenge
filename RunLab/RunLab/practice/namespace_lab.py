environment = "Production"  # global namespace


def execute_simulation():
    environmment = "Development"  # outer function enclosing

    def validate_simulation():
        environmment = "Testing"  # inner function enclosing
        print(f"inner fn {environmment}")  # this will print Testing

    validate_simulation()
    print(f"outer fn {environmment}")  # this will print "Development"


execute_simulation()
print(f"variable {environment}")  # global namespacing
