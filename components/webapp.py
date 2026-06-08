from pulumi_azure_native import web

def create_web_app(name, resource_group_name, plan_id):
    return web.WebApp(
        name,
        resource_group_name=resource_group_name,
        server_farm_id=plan_id,
        https_only=True
    )