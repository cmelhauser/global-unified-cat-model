FROM mambaorg/micromamba:1.5.10

WORKDIR /repo

COPY --chown=$MAMBA_USER:$MAMBA_USER environment.yml /repo/environment.yml

RUN micromamba create -y -n gucm -f /repo/environment.yml && \
    micromamba clean --all --yes

ENV PATH=/opt/conda/envs/gucm/bin:$PATH

COPY --chown=$MAMBA_USER:$MAMBA_USER . /repo

CMD ["python", "-c", "import gucm; print(getattr(gucm, '__version__', 'unknown'))"]
