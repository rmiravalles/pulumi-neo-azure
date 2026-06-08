import pulumi
from pulumi_azure_native import resources, storage, web

# Resource Group
resource_group = resources.ResourceGroup("demo-rg")

# Storage Account
storage_account = storage.StorageAccount(
    "demostorage",
    resource_group_name=resource_group.name,
    sku=storage.SkuArgs(name="Standard_LRS"),
    kind="StorageV2"
)

# App Service Plan
plan = web.AppServicePlan(
    "demo-plan",
    resource_group_name=resource_group.name,
    sku={"name": "B1", "tier": "Basic"}
)

# Web App
app = web.WebApp(
    "demo-app",
    resource_group_name=resource_group.name,
    server_farm_id=plan.id,
)

pulumi.export("endpoint", app.default_host_name)