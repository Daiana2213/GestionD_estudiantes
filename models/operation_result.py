class OperationResult:
    def __init__(self, message="", success=True, data=None):
        self.message = message
        self.success = success
        self.data = data
