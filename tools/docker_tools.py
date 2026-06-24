import docker

docker_client = docker.from_env()


def get_container_logs(container_name: str, lines: int) -> str:
    """
    Return last N lines from container logs.
    """

    try:
        container = docker_client.containers.get(container_name)

        logs = container.logs(tail=lines)

        return logs.decode("utf-8")

    except docker.errors.NotFound:
        return f"Container '{container_name}' not found"

    except Exception as e:
        return f"Error: {e}"