variable "subscription_id" {
  description = "Azure subscription ID. Supply through TF_VAR_subscription_id."
  type        = string
  sensitive   = true
}
variable "location" {
  type    = string
  default = "Central India"
}
variable "prefix" {
  type    = string
  default = "devsecopsdemo"
}
variable "environment" {
  type    = string
  default = "dev"
}
