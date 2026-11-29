import time
from concurrent.futures import ThreadPoolExecutor
import grpc
import catalog_pb2 as pb

products = {
    1: ("Mouse", 900),
    2: ("Keyboard", 1800),
    3: ("Monitor", 12000),
    4: ("Headphones", 2500),
    5: ("Webcam", 1500)
}


def get_product(request, context):
    if request.id <= 0:
        context.abort(grpc.StatusCode.INVALID_ARGUMENT, "ID must be positive")
    if request.id not in products:
        context.abort(grpc.StatusCode.NOT_FOUND, "Product not found")
    time.sleep(0.12)
    name, price = products[request.id]
    return pb.Product(id=request.id, name=name, price=price)


def list_products(request, context):
    for id, (name, price) in products.items():
        if not context.is_active():
            return
        yield pb.Product(id=id, name=name, price=price)


def main():
    server = grpc.server(ThreadPoolExecutor(max_workers=8))
    handlers = {
        "GetProduct": grpc.unary_unary_rpc_method_handler(
            get_product, request_deserializer=pb.ProductRequest.FromString,
            response_serializer=pb.Product.SerializeToString),
        "ListProducts": grpc.unary_stream_rpc_method_handler(
            list_products, request_deserializer=pb.ListRequest.FromString,
            response_serializer=pb.Product.SerializeToString)
    }
    server.add_generic_rpc_handlers((grpc.method_handlers_generic_handler("catalog.Catalog", handlers),))
    if not server.add_insecure_port("127.0.0.1:50051"):
        raise RuntimeError("Cannot start server")
    server.start()
    print("Server started: 127.0.0.1:50051", flush=True)
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        server.stop(2).wait()


if __name__ == "__main__":
    main()
