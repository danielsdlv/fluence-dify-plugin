from dify_plugin import OAICompatLargeLanguageModel

ENDPOINT_URL = "https://api.fluence.cloud/v1"


def _with_endpoint(credentials: dict) -> dict:
    return {**credentials, "endpoint_url": ENDPOINT_URL, "mode": "chat",
            "function_calling_type": "tool_call", "stream_function_calling": "supported"}


class FluenceLargeLanguageModel(OAICompatLargeLanguageModel):
    def _invoke(self, model, credentials, prompt_messages, model_parameters,
                tools=None, stop=None, stream=True, user=None):
        return super()._invoke(model, _with_endpoint(credentials), prompt_messages,
                               model_parameters, tools, stop, stream, user)

    def validate_credentials(self, model, credentials):
        super().validate_credentials(model, _with_endpoint(credentials))

    def get_customizable_model_schema(self, model, credentials):
        return super().get_customizable_model_schema(model, _with_endpoint(credentials))

    def get_num_tokens(self, model, credentials, prompt_messages, tools=None):
        return super().get_num_tokens(model, _with_endpoint(credentials), prompt_messages, tools)
