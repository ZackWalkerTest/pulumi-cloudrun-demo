import pulumi
from pulumi import ComponentResource, ResourceOptions

import pulumi_gcp as gcp
import pulumi_docker as docker

# Create reusable WebApplication class definition
class WebApplication(ComponentResource):
    def __init__(
        self,
        name: str,
        message: str,
        opts: ResourceOptions = None,
    ):
        super().__init__(
            "custom:resource:WebApplication",
            name,
            None,
            opts,
        )

        # Artifact Registry Repository

        repository = gcp.artifactregistry.Repository(
            f"{name}-repo",
            repository_id=f"{name}-repo",
            format="DOCKER",
            location="us-central1",
            opts=ResourceOptions(parent=self),
        )

        # Build + Push Docker Image

        image_name = pulumi.Output.concat(
            repository.location,
            "-docker.pkg.dev/",
            gcp.config.project,
            "/",
            repository.repository_id,
            "/app-image:latest",
        )

        app_image = docker.Image(
            f"{name}-image",
            image_name=image_name,
            build={
                "context": "../app",
                "platform": "linux/amd64",
            },
            opts=ResourceOptions(parent=self),
        )

        # Cloud Run Service

        service = gcp.cloudrun.Service(
            f"{name}-service",
            location="us-central1",
            template=gcp.cloudrun.ServiceTemplateArgs(
                spec=gcp.cloudrun.ServiceTemplateSpecArgs(
                    containers=[
                        gcp.cloudrun.ServiceTemplateSpecContainerArgs(
                            image=app_image.image_name,
                            envs=[
                                gcp.cloudrun.ServiceTemplateSpecContainerEnvArgs(
                                    name="MESSAGE",
                                    value=message,
                                )
                            ],
                        )
                    ]
                )
            ),
            traffics=[
                gcp.cloudrun.ServiceTrafficArgs(
                    percent=100,
                    latest_revision=True,
                )
            ],
            opts=ResourceOptions(parent=self),
        )

        # Allow Public Access

        iam_member = gcp.cloudrun.IamMember(
            f"{name}-invoker",
            service=service.name,
            location=service.location,
            role="roles/run.invoker",
            member="allUsers",
            opts=ResourceOptions(parent=self),
        )

        # Export URL

        self.url = service.statuses.apply(
            lambda statuses: statuses[0].url
        )

        self.register_outputs({
            "url": self.url,
        })