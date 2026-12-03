"""Run every step of the tutorial in order against your AWS account.

The script creates two buckets, works with a few small objects, and then
deletes everything it created.
"""

import tempfile
from pathlib import Path

from helpers import (
    copy_to_bucket,
    create_bucket,
    create_temp_file,
    delete_all_objects,
    enable_bucket_versioning,
    s3_resource,
)

# Common Operations: Creating a Bucket
first_bucket_name, first_response = create_bucket(
    bucket_prefix="firstpythonbucket",
    s3_connection=s3_resource.meta.client,
)
print(first_response)
second_bucket_name, second_response = create_bucket(
    bucket_prefix="secondpythonbucket", s3_connection=s3_resource
)
print(second_response)

# Naming Your Files
first_file_name = create_temp_file(300, "firstfile.txt", "f")

# Creating Bucket and Object Instances
first_bucket = s3_resource.Bucket(name=first_bucket_name)
first_object = s3_resource.Object(
    bucket_name=first_bucket_name, key=first_file_name
)

# Understanding Sub-Resources
first_object_again = first_bucket.Object(first_file_name)
first_bucket_again = first_object.Bucket()

# Uploading a File (the tutorial shows three equivalent ways)
s3_resource.Object(first_bucket_name, first_file_name).upload_file(
    Filename=first_file_name
)
first_object.upload_file(first_file_name)
s3_resource.Bucket(first_bucket_name).upload_file(
    Filename=first_file_name, Key=first_file_name
)
s3_resource.meta.client.upload_file(
    Filename=first_file_name, Bucket=first_bucket_name, Key=first_file_name
)

# Downloading a File (to your system's temporary directory)
s3_resource.Object(first_bucket_name, first_file_name).download_file(
    str(Path(tempfile.gettempdir()) / first_file_name)
)

# Copying an Object Between Buckets
copy_to_bucket(first_bucket_name, second_bucket_name, first_file_name)

# Deleting an Object
s3_resource.Object(second_bucket_name, first_file_name).delete()

# Advanced Configurations: ACL (Access Control Lists)
# Practice setup only: re-enable ACLs and lift the public access block
s3_resource.meta.client.put_bucket_ownership_controls(
    Bucket=first_bucket_name,
    OwnershipControls={"Rules": [{"ObjectOwnership": "ObjectWriter"}]},
)
s3_resource.meta.client.delete_public_access_block(Bucket=first_bucket_name)

second_file_name = create_temp_file(400, "secondfile.txt", "s")
second_object = s3_resource.Object(first_bucket.name, second_file_name)
second_object.upload_file(second_file_name, ExtraArgs={"ACL": "public-read"})
second_object_acl = second_object.Acl()
print(second_object_acl.grants)
response = second_object_acl.put(ACL="private")
print(second_object_acl.grants)

# Encryption
third_file_name = create_temp_file(300, "thirdfile.txt", "t")
third_object = s3_resource.Object(first_bucket_name, third_file_name)
third_object.upload_file(
    third_file_name, ExtraArgs={"ServerSideEncryption": "AES256"}
)
print(third_object.server_side_encryption)

# Storage
third_object.upload_file(
    third_file_name,
    ExtraArgs={
        "ServerSideEncryption": "AES256",
        "StorageClass": "STANDARD_IA",
    },
)
third_object.reload()
print(third_object.storage_class)

# Versioning
enable_bucket_versioning(first_bucket_name)
s3_resource.Object(first_bucket_name, first_file_name).upload_file(
    first_file_name
)
s3_resource.Object(first_bucket_name, first_file_name).upload_file(
    third_file_name
)
s3_resource.Object(first_bucket_name, second_file_name).upload_file(
    second_file_name
)
print(s3_resource.Object(first_bucket_name, first_file_name).version_id)

# Traversals: Bucket Traversal
for bucket in s3_resource.buckets.all():
    print(bucket.name)

for bucket_dict in s3_resource.meta.client.list_buckets().get("Buckets"):
    print(bucket_dict["Name"])

# Object Traversal
for obj in first_bucket.objects.all():
    print(obj.key)

for obj in first_bucket.objects.all():
    subsrc = obj.Object()
    print(
        obj.key,
        obj.storage_class,
        obj.last_modified,
        subsrc.version_id,
        subsrc.metadata,
    )

# Deleting Buckets and Objects
delete_all_objects(first_bucket_name)
s3_resource.Object(second_bucket_name, first_file_name).upload_file(
    first_file_name
)
delete_all_objects(second_bucket_name)

s3_resource.Bucket(first_bucket_name).delete()
s3_resource.meta.client.delete_bucket(Bucket=second_bucket_name)
