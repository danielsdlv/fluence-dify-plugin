# Privacy

This plugin sends requests only to the Fluence Inference API at `https://api.fluence.cloud/v1`.

Each request can include the model ID, prompts, conversation messages, tool definitions and request parameters. The API key is sent as a Bearer token. Responses, token usage and errors go back to Dify.

The plugin adds no storage, analytics or telemetry. Fluence handles the data it receives under its own terms: https://inference.fluence.cloud
