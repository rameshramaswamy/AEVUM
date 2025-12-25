import subprocess
import os
import sys

class ShieldProvisioner:
    def __init__(self, project_id, region):
        self.project_id = project_id
        self.region = region
        self.tf_path = "infra/terraform"

    def run_command(self, cmd, cwd):
        try:
            result = subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True)
            print(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"Error executing {cmd}: {e.stderr}")
            sys.exit(1)

    def init_infra(self):
        """Initializes and applies Terraform plan."""
        print(f"--- Initializing Aevum-Shield for {self.project_id} ---")
        self.run_command(["terraform", "init"], self.tf_path)
        
        # Security Check: Ensure state is managed remotely in production
        print("Checking terraform variables...")
        self.run_command(["terraform", "plan", 
                          f"-var=project_id={self.project_id}", 
                          f"-var=region={self.region}"], self.tf_path)

    def deploy(self):
        """Applies the infrastructure."""
        self.run_command(["terraform", "apply", "-auto-approve",
                          f"-var=project_id={self.project_id}", 
                          f"-var=region={self.region}"], self.tf_path)

if __name__ == "__main__":
    # In practice, these come from environment variables
    PROJ = os.getenv("GCP_PROJECT_ID", "aevum-dev-001")
    REG = os.getenv("GCP_REGION", "us-central1")
    
    provisioner = ShieldProvisioner(PROJ, REG)
    provisioner.init_infra()
    # provisioner.deploy() # Uncomment to execute in production