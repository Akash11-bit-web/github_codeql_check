
variable "subscription_id" {
  type = string
}

variable "resource_group_name" {
  type    = string
  default = "rg-terraform-oidc-demo"
}

variable "location" {
  type    = string
  default = "Central India"
}
