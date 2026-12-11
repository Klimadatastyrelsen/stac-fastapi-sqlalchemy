"""CRS responses must serialize without the optional orjson dependency."""

import json
from datetime import date

import pytest
from stac_fastapi.extensions.core import CrsExtension

from stac_fastapi.sqlalchemy.core import CoreCrudClient


@pytest.fixture(autouse=True)
def cleanup():
    """Override database cleanup for these response-only tests."""
    yield


@pytest.mark.parametrize(
    "calibration_date,crs,expected_date",
    [
        (date(2021, 6, 7), None, "2021-06-07"),
        (None, "http://www.opengis.net/def/crs/EPSG/0/25832", None),
    ],
)
def test_crs_response_serializes_calibration_date(
    db_session, calibration_date, crs, expected_date
):
    extension = CrsExtension()
    client = CoreCrudClient(session=db_session, extensions=[extension])
    content = {
        "type": "Feature",
        "properties": {
            "pers:interior_orientation": {"calibration_date": calibration_date}
        },
    }

    response = client.create_crs_response(content, crs)

    assert response.headers["Content-Crs"] == (crs or extension.storageCrs)
    assert response.headers["content-type"] == "application/geo+json"
    properties = json.loads(response.body)["properties"]
    assert properties["pers:interior_orientation"]["calibration_date"] == expected_date
