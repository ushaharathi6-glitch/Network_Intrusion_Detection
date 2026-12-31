
from ml_detector import predict_network_traffic

# Example network record
sample_data = {
    "duration": 0,
    "protocol_type_tcp": 1,
    "service_http": 1,
    "flag_SF": 1,
    "src_bytes": 500,
    "dst_bytes": 1200
}

result = predict_network_traffic(sample_data)

print("UNISHIELD AI - NETWORK DETECTION")
print("--------------------------------")
print("Status:", result["status"])
print("Message:", result["message"])
