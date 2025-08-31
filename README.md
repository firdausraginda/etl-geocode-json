## put LocationIQ API key on `.env` file
```
LOCATIONIQ_API_KEY=<api_key>
```

## how to run
simply run this command
```
docker compose up -d
```

## how to run unit-test
```
# create virtual env
python3 -m venv vir-env

# activate virtual env
source vir-env/bin/activate

# install lib
pip install -r requirements.txt

# run pytest command on root dir
pytest
```