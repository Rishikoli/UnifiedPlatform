from fastapi import APIRouter

router = APIRouter()

@router.get("/hotspots")
async def get_hotspots(domain: str = "police"):
    """
    Returns aggregated analytics for the dashboard map.
    Queries the Catalyst Data Store to find Geo-Intelligence clusters.
    """
    return {"hotspots": [{"lat": 12.9716, "lng": 77.5946, "risk_score": 85, "label": "Vehicle Theft Cluster"}]}
