terraform {
  required_version = ">= 1.9"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 4.7"
    }
  }
}

provider "docker" {}

resource "docker_network" "permits" {
  name = "permits-${var.environment}"
}

# The same block creates both colours, so blue and green cannot differ by accident.
resource "docker_container" "app" {
  for_each = var.releases

  name         = "permits-${var.environment}-${each.key}"
  image        = each.value
  memory       = 128 # MB
  memory_swap  = 256
  restart      = "unless-stopped"
  env          = ["COLOUR=${each.key}"]
  network_mode = "bridge"

  networks_advanced {
    name = docker_network.permits.name
  }

  labels {
    label = "owner"
    value = "digital-permits-team"
  }
}
