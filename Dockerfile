FROM mambaorg/micromamba:1.5.10

WORKDIR /repo

COPY --chown=$MAMBA_USER:$MAMBA_USER environment.yml /repo/environment.yml
RUN micromamba install -y -n base -f environment.yml && micromamba clean --all --yes

COPY --chown=$MAMBA_USER:$MAMBA_USER . /repo
ARG MAMBA_DOCKERFILE_ACTIVATE=1
RUN pip install -e ".[dev]"

CMD ["python", "run_pipeline.py", "--dry-run"]
