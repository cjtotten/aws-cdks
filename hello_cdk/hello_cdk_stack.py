from aws_cdk import (
    # Duration,
    Stack,
    # aws_sqs as sqs,
    aws_lambda as _lambda, # Import the Lambda module
    CfnOutput # Import CfnOutput
)
from constructs import Construct

class HelloCdkStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # The code that defines your stack goes here
        # Define the Lambda function
        my_function = _lambda.Function(
            self, "HellowWorldFunction",
            runtime =_lambda.Runtime.NODEJS_20_X, # any supported Node.js runtime
            handler = "index.handler",
            code = _lambda.Code.from_inline(
                """
                exports.handler = async function(event) {
                    return {
                        statusCode: 200,
                        body: JSON.stringify('Hellow World!'),
                    };
                };
                """
            ),
        )

        # Define the lambda function resource
        my_function_url = my_function.add_function_url(
            auth_type = _lambda.FunctionUrlAuthType.NONE,
        )

        # Define the Lambda function URL resource
        CfnOutput(self, "myFunctionUrlOutput", value=my_function_url.url)

        # example resource
        # queue = sqs.Queue(
        #     self, "HelloCdkQueue",
        #     visibility_timeout=Duration.seconds(300),
        # )
