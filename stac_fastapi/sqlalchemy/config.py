"""Postgres API configuration."""
from typing import Set

from stac_fastapi.types.config import ApiSettings


class SqlalchemySettings(ApiSettings):
    """Postgres-specific API settings.

    Attributes:
        postgres_user: postgres username.
        postgres_pass: postgres password.
        postgres_host_reader: hostname for the reader connection.
        postgres_host_writer: hostname for the writer connection.
        postgres_port: database port.
        postgres_dbname: database name.
        oidc_enabled: require a valid bearer token on every route but the ping.
        oidc_issuer: exact `iss` value tokens must carry.
        oidc_audience: `aud` value tokens must carry.
        oidc_jwks_url: endpoint serving the issuer's signing keys.
        oidc_introspection_url: RFC 7662 endpoint resolving opaque API keys.
        oidc_introspection_client_id: this API's OAuth client at the issuer.
        oidc_introspection_client_secret: secret the introspection call authenticates with.
        oidc_introspection_webservice: this API's gateway path; a key reaching it needs no `aud`.
    """

    postgres_user: str
    postgres_pass: str
    postgres_host_reader: str
    postgres_host_writer: str
    postgres_port: str
    postgres_dbname: str

    oidc_enabled: bool = False
    oidc_issuer: str = ""
    oidc_audience: str = ""
    oidc_jwks_url: str = ""
    oidc_introspection_url: str = ""
    oidc_introspection_client_id: str = ""
    oidc_introspection_client_secret: str = ""
    oidc_introspection_webservice: str = ""

    connect_args={"options": "-c statement_timeout=10000"}


    # Fields which are defined by STAC but not included in the database model
    forbidden_fields: Set[str] = {"type"}

    # Fields which are item properties but indexed as distinct fields in the database model
    indexed_fields: Set[str] = {"datetime"}

    @property
    def reader_connection_string(self):
        """Create reader psql connection string."""
        return f"postgresql://{self.postgres_user}:{self.postgres_pass}@{self.postgres_host_reader}:{self.postgres_port}/{self.postgres_dbname}"

    @property
    def writer_connection_string(self):
        """Create writer psql connection string."""
        return f"postgresql://{self.postgres_user}:{self.postgres_pass}@{self.postgres_host_writer}:{self.postgres_port}/{self.postgres_dbname}"
