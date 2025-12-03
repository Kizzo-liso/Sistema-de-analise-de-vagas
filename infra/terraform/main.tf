provider "postgresql" {
  host     = var.db_host
  port     = var.db_port
  username = var.db_username
  password = var.db_password
  database = var.db_name
}

resource "postgresql_database" "job_market_db" {
  name = var.db_name
}

resource "postgresql_role" "job_market_user" {
  name     = var.db_username
  password = var.db_password
  login    = true
}

resource "postgresql_grant" "job_market_grant" {
  database = postgresql_database.job_market_db.name
  role     = postgresql_role.job_market_user.name
  privileges = [
    "CONNECT",
    "CREATE",
    "TEMPORARY",
  ]
}

variable "db_host" {
  description = "The database host"
  type        = string
}

variable "db_port" {
  description = "The database port"
  type        = number
  default     = 5432
}

variable "db_username" {
  description = "The database username"
  type        = string
}

variable "db_password" {
  description = "The database password"
  type        = string
}

variable "db_name" {
  description = "The name of the database"
  type        = string
}