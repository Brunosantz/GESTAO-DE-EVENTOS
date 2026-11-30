from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# Importa os modelos e o Base da API.
# O arquivo possui espaços no nome; por isso o carregamento é feito dinamicamente.
import importlib.util
spec = importlib.util.spec_from_file_location("gestao_eventos_api", ROOT / "GESTAO DE EVENTOS.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

target_metadata = module.Base.metadata

config = context.config
config.set_main_option(
    "sqlalchemy.url",
    module.DATABASE_URL.replace("%", "%%")
)

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True, dialect_opts={"paramstyle": "named"})
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
