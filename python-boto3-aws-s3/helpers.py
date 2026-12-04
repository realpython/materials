import uuid

import boto3

s3_resource = boto3.resource("s3")


def create_bucket_name(bucket_prefix):
    # The generated bucket name must be between 3 and 63 chars long
    return "".join([bucket_prefix, str(uuid.uuid4())])


def create_bucket(bucket_prefix, s3_connection):
    session = boto3.session.Session()
    current_region = session.region_name
    bucket_name = create_bucket_name(bucket_prefix)
    if current_region == "us-east-1":
        bucket_response = s3_connection.create_bucket(Bucket=bucket_name)
    else:
        bucket_response = s3_connection.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={"LocationConstraint": current_region},
        )
    print(bucket_name, current_region)
    return bucket_name, bucket_response


def create_temp_file(size, file_name, file_content):
    random_file_name = "".join([str(uuid.uuid4().hex[:6]), file_name])
    with open(random_file_name, "w") as f:
        f.write(str(file_content) * size)
    return random_file_name


def copy_to_bucket(bucket_from_name, bucket_to_name, file_name):
    copy_source = {"Bucket": bucket_from_name, "Key": file_name}
    s3_resource.Object(bucket_to_name, file_name).copy(copy_source)


def enable_bucket_versioning(bucket_name):
    bkt_versioning = s3_resource.BucketVersioning(bucket_name)
    bkt_versioning.enable()
    print(bkt_versioning.status)


def delete_all_objects(bucket_name):
    res = []
    bucket = s3_resource.Bucket(bucket_name)
    for obj_version in bucket.object_versions.all():
        res.append(
            {"Key": obj_version.object_key, "VersionId": obj_version.id}
        )
    print(res)
    bucket.delete_objects(Delete={"Objects": res})
