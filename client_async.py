import asyncio
import time
import grpc
import catalog_pb2 as pb


async def get_product(get, id, timeout=2):
    try:
        return await get(pb.ProductRequest(id=id), timeout=timeout)
    except grpc.aio.AioRpcError as error:
        print(f"ID {id}: {error.code().name}: {error.details()}")
        return None


async def main():
    async with grpc.aio.insecure_channel("127.0.0.1:50051") as channel:
        get = channel.unary_unary(
            "/catalog.Catalog/GetProduct", request_serializer=pb.ProductRequest.SerializeToString,
            response_deserializer=pb.Product.FromString)
        listing = channel.unary_stream(
            "/catalog.Catalog/ListProducts", request_serializer=pb.ListRequest.SerializeToString,
            response_deserializer=pb.Product.FromString)
        try:
            async for product in listing(pb.ListRequest(), timeout=2):
                print("Stream:", product.id, product.name, product.price)
        except grpc.aio.AioRpcError as error:
            print("Stream error:", error.code().name, error.details())
            return
        ids = range(1, 6)
        start = time.perf_counter()
        sequential = [await get_product(get, id) for id in ids]
        t1 = time.perf_counter() - start
        start = time.perf_counter()
        parallel = await asyncio.gather(*(get_product(get, id) for id in ids))
        t2 = time.perf_counter() - start
        if all(sequential) and sequential == parallel:
            print(f"Sequential: {t1:.4f} s")
            print(f"Parallel: {t2:.4f} s")
            print(f"Speedup: {t1/t2:.2f}x")
        else:
            print("Benchmark failed")
        await get_product(get, 0)
        await get_product(get, 99)
        await get_product(get, 1, timeout=0.01)


if __name__ == "__main__":
    asyncio.run(main())
