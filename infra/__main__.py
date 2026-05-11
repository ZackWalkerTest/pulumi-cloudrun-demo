import pulumi

from webapp import WebApplication

config = pulumi.Config()

message = config.require("message")

app = WebApplication(
    "demo-app",
    message=message,
)

pulumi.export("url", app.url)
