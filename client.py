import grpc
import catalog_pb2 as pb


def main():
    with grpc.insecure_channel("127.0.0.1:50051") as channel:
        get = channel.unary_unary(
            "/catalog.Catalog/GetProduct", request_serializer=pb.ProductRequest.SerializeToString,
            response_deserializer=pb.Product.FromString)
        listing = channel.unary_stream(
            "/catalog.Catalog/ListProducts", request_serializer=pb.ListRequest.SerializeToString,
            response_deserializer=pb.Product.FromString)
        try:
            product = get(pb.ProductRequest(id=1), timeout=2)
            print("Unary:", product.id, product.name, product.price)
            print("Streaming:")
            for product in listing(pb.ListRequest(), timeout=2):
                print(product.id, product.name, product.price)
        except grpc.RpcError as error:
            print("Error:", error.code().name, error.details())


if __name__ == "__main__":
    main()
