
FROM python:3.12


WORKDIR /app


COPY simple_compound.py .


CMD ["python","simple_compound.py"]