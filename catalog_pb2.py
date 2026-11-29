from google.protobuf import descriptor_pool
from google.protobuf.internal import builder

DESCRIPTOR = descriptor_pool.Default().AddSerializedFile(b'\n\rcatalog.proto\x12\x07catalog" \n\x0eProductRequest\x12\x0e\n\x02id\x18\x01 \x01(\x05R\x02id"\r\n\x0bListRequest"C\n\x07Product\x12\x0e\n\x02id\x18\x01 \x01(\x05R\x02id\x12\x12\n\x04name\x18\x02 \x01(\tR\x04name\x12\x14\n\x05price\x18\x03 \x01(\x05R\x05price2|\n\x07Catalog\x127\n\nGetProduct\x12\x17.catalog.ProductRequest\x1a\x10.catalog.Product\x128\n\x0cListProducts\x12\x14.catalog.ListRequest\x1a\x10.catalog.Product0\x01b\x06proto3')
builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, globals())
builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, "catalog_pb2", globals())
