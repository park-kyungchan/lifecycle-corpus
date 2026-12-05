---
title: "List Model Studio Trainers"
source_url: "https://www.palantir.com/docs/foundry/api/v2/models-v2-resources/model-studio-trainers/list-model-studio-trainers/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is rendered from pageProps.page.content of the API reference page: its description text unchanged, then the whole content object as served, as JSON."
---
# List Model Studio Trainers

`GET /api/v2/models/modelStudioTrainers`

Operation: `v2.listModelStudioTrainers`

:::callout{theme=warning title=Warning}
  This endpoint is in preview and may be modified or removed at any time.
  To use this endpoint, add `preview=true` to the request query parameters.
:::

Lists all available trainers for Model Studios.

Third-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.

## Content as served (endpoint)

```json
{
  "type": "endpoint",
  "endpoint": {
    "operationId": "v2.listModelStudioTrainers",
    "path": "/api/v2/models/modelStudioTrainers",
    "operationType": {
      "type": "get",
      "get": {}
    },
    "description": ":::callout{theme=warning title=Warning}\n  This endpoint is in preview and may be modified or removed at any time.\n  To use this endpoint, add `preview=true` to the request query parameters.\n:::\n\nLists all available trainers for Model Studios.\n\nThird-party applications using this endpoint via OAuth2 must request the following operation scope: `api:models-read`.\n",
    "scopes": [
      {
        "name": "api:models-read"
      }
    ],
    "pathParameters": [],
    "queryParameters": [
      {
        "name": "preview",
        "description": "Enables the use of preview functionality.",
        "generalDescription": null,
        "type": {
          "type": "booleanType",
          "booleanType": {}
        },
        "required": false,
        "format": null,
        "example": "true",
        "children": []
      }
    ],
    "request": null,
    "response": {
      "body": {
        "name": "ListModelStudioTrainersResponse",
        "description": null,
        "generalDescription": null,
        "type": {
          "type": "objectType",
          "objectType": {}
        },
        "required": true,
        "format": null,
        "example": "{\"data\":[{\"outputs\":{\"model\":{\"name\":\"Output model\",\"optional\":false,\"type\":{\"type\":\"model\",\"model\":{\"modelApiAliases\":[{\"alias\":\"input_df\",\"description\":\"Input dataset\"},{\"alias\":\"output_df\",\"description\":\"Output dataset\"}]}}}},\"customConfigSchema\":{\"$schema\":\"https://json-schema.org/draft/2020-12/schema\",\"title\":\"AutoGluonTabularRegressionConfig\",\"type\":\"object\",\"additionalProperties\":false,\"properties\":{\"eval_metric\":{\"title\":\"Evaluation metric\",\"default\":\"mean_squared_error\",\"$ref\":\"#/$defs/RegressionMetricType\"},\"presets\":{\"title\":\"Training presets\",\"default\":\"medium_quality\",\"$ref\":\"#/$defs/PresetsType\"},\"refit_full\":{\"title\":\"Refit on full data\",\"description\":\"After evaluation, refit the best model on the combined training and test data.\",\"type\":\"boolean\",\"default\":false}},\"$defs\":{\"PresetsType\":{\"title\":\"PresetsType\",\"description\":\"Pre-built training presets\",\"oneOf\":[{\"type\":\"string\",\"const\":\"best_quality\",\"description\":\"Best predictive accuracy, at the cost of training and inference speed.\"},{\"type\":\"string\",\"const\":\"medium_quality\",\"description\":\"Medium predictive accuracy with very fast inference and very fast training time.\"}]},\"RegressionMetricType\":{\"title\":\"RegressionMetricType\",\"description\":\"The metric to optimize for when selecting the best model.\",\"oneOf\":[{\"type\":\"string\",\"const\":\"root_mean_squared_error\",\"description\":\"Measures the square root of the average squared differences between predicted and actual values.\"},{\"type\":\"string\",\"const\":\"mean_squared_error\",\"description\":\"The average of the squared differences between predicted and actual values.\"}]}}},\"inputs\":{\"input_df\":{\"name\":\"Training dataset\",\"description\":\"Input dataset for training. If no testing dataset is provided, 20% of this dataset will be held out as a test dataset for evaluation.\",\"optional\":false,\"type\":{\"type\":\"dataset\",\"dataset\":{\"role\":\"TRAINING\",\"columnsTypeSpecs\":{\"target_column\":{\"name\":\"Target column\",\"isTarget\":true,\"allowMultiple\":false,\"optional\":false,\"supportedTypes\":[{\"type\":\"grouped\",\"grouped\":\"NUMERIC\"}]}}}}},\"test_df\":{\"name\":\"Test dataset\",\"description\":\"Input dataset for testing. Used for evaluating the best model only.\",\"optional\":true,\"type\":{\"type\":\"dataset\",\"dataset\":{\"role\":\"TEST\",\"columnsTypeSpecs\":{}}}}},\"name\":\"AutoGluon Tabular Regression Trainer\",\"description\":\"Regression with AutoGluon TabularPredictor\",\"experimental\":false,\"type\":\"GENERIC\",\"version\":\"0.388.0\",\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\"}]}",
        "children": [
          {
            "name": "data",
            "description": null,
            "generalDescription": null,
            "type": {
              "type": "listType",
              "listType": {
                "listItemAlias": "ModelStudioTrainer",
                "listItemType": {
                  "type": "objectType",
                  "objectType": {}
                }
              }
            },
            "required": false,
            "format": null,
            "example": "",
            "children": [
              {
                "name": "ModelStudioTrainer",
                "description": null,
                "generalDescription": null,
                "type": {
                  "type": "objectType",
                  "objectType": {}
                },
                "required": true,
                "format": null,
                "example": null,
                "children": [
                  {
                    "name": "trainerId",
                    "description": "The Resource Identifier (RID) of a trainer.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": {
                      "type": "stringFormat",
                      "stringFormat": {}
                    },
                    "example": "ri.models..trainer.autogluon_tabular_regression",
                    "children": []
                  },
                  {
                    "name": "version",
                    "description": "The version of this trainer.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "0.388.0",
                    "children": []
                  },
                  {
                    "name": "name",
                    "description": "Human-readable name of the trainer.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "AutoGluon Tabular Regression Trainer",
                    "children": []
                  },
                  {
                    "name": "type",
                    "description": "The category of machine learning task this trainer is designed to solve.",
                    "generalDescription": null,
                    "type": {
                      "type": "enumType",
                      "enumType": {
                        "items": [
                          "GENERIC",
                          "TIME_SERIES",
                          "TABULAR_REGRESSION",
                          "TABULAR_CLASSIFICATION",
                          "LLM_FINETUNING",
                          "VLM_FINETUNING"
                        ]
                      }
                    },
                    "required": true,
                    "format": null,
                    "example": "GENERIC",
                    "children": []
                  },
                  {
                    "name": "description",
                    "description": "Description of what this trainer does and its capabilities.",
                    "generalDescription": null,
                    "type": {
                      "type": "stringType",
                      "stringType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "Regression with AutoGluon TabularPredictor",
                    "children": []
                  },
                  {
                    "name": "customConfigSchema",
                    "description": "JSON schema defining the custom configuration parameters for this trainer.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"$schema\":\"https://json-schema.org/draft/2020-12/schema\",\"title\":\"AutoGluonTabularRegressionConfig\",\"type\":\"object\",\"additionalProperties\":false,\"properties\":{\"eval_metric\":{\"title\":\"Evaluation metric\",\"default\":\"mean_squared_error\",\"$ref\":\"#/$defs/RegressionMetricType\"},\"presets\":{\"title\":\"Training presets\",\"default\":\"medium_quality\",\"$ref\":\"#/$defs/PresetsType\"},\"refit_full\":{\"title\":\"Refit on full data\",\"description\":\"After evaluation, refit the best model on the combined training and test data.\",\"type\":\"boolean\",\"default\":false}},\"$defs\":{\"PresetsType\":{\"title\":\"PresetsType\",\"description\":\"Pre-built training presets\",\"oneOf\":[{\"type\":\"string\",\"const\":\"best_quality\",\"description\":\"Best predictive accuracy, at the cost of training and inference speed.\"},{\"type\":\"string\",\"const\":\"medium_quality\",\"description\":\"Medium predictive accuracy with very fast inference and very fast training time.\"}]},\"RegressionMetricType\":{\"title\":\"RegressionMetricType\",\"description\":\"The metric to optimize for when selecting the best model.\",\"oneOf\":[{\"type\":\"string\",\"const\":\"root_mean_squared_error\",\"description\":\"Measures the square root of the average squared differences between predicted and actual values.\"},{\"type\":\"string\",\"const\":\"mean_squared_error\",\"description\":\"The average of the squared differences between predicted and actual values.\"}]}}}",
                    "children": []
                  },
                  {
                    "name": "inputs",
                    "description": "Input specifications for this trainer.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"input_df\":{\"name\":\"Training dataset\",\"description\":\"Input dataset for training. If no testing dataset is provided, 20% of this dataset will be held out as a test dataset for evaluation.\",\"optional\":false,\"type\":{\"type\":\"dataset\",\"dataset\":{\"role\":\"TRAINING\",\"columnsTypeSpecs\":{\"target_column\":{\"name\":\"Target column\",\"isTarget\":true,\"allowMultiple\":false,\"optional\":false,\"supportedTypes\":[{\"type\":\"grouped\",\"grouped\":\"NUMERIC\"}]}}}}},\"test_df\":{\"name\":\"Test dataset\",\"description\":\"Input dataset for testing. Used for evaluating the best model only.\",\"optional\":true,\"type\":{\"type\":\"dataset\",\"dataset\":{\"role\":\"TEST\",\"columnsTypeSpecs\":{}}}}}",
                    "children": []
                  },
                  {
                    "name": "outputs",
                    "description": "Output specifications for this trainer.",
                    "generalDescription": null,
                    "type": {
                      "type": "anyType",
                      "anyType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "{\"model\":{\"name\":\"Output model\",\"optional\":false,\"type\":{\"type\":\"model\",\"model\":{\"modelApiAliases\":[{\"alias\":\"input_df\",\"description\":\"Input dataset\"},{\"alias\":\"output_df\",\"description\":\"Output dataset\"}]}}}}",
                    "children": []
                  },
                  {
                    "name": "experimental",
                    "description": "Whether this trainer is experimental and may have breaking changes.",
                    "generalDescription": null,
                    "type": {
                      "type": "booleanType",
                      "booleanType": {}
                    },
                    "required": true,
                    "format": null,
                    "example": "false",
                    "children": []
                  }
                ]
              }
            ]
          }
        ]
      },
      "example": "{\"data\":[{\"outputs\":{\"model\":{\"name\":\"Output model\",\"optional\":false,\"type\":{\"type\":\"model\",\"model\":{\"modelApiAliases\":[{\"alias\":\"input_df\",\"description\":\"Input dataset\"},{\"alias\":\"output_df\",\"description\":\"Output dataset\"}]}}}},\"customConfigSchema\":{\"$schema\":\"https://json-schema.org/draft/2020-12/schema\",\"title\":\"AutoGluonTabularRegressionConfig\",\"type\":\"object\",\"additionalProperties\":false,\"properties\":{\"eval_metric\":{\"title\":\"Evaluation metric\",\"default\":\"mean_squared_error\",\"$ref\":\"#/$defs/RegressionMetricType\"},\"presets\":{\"title\":\"Training presets\",\"default\":\"medium_quality\",\"$ref\":\"#/$defs/PresetsType\"},\"refit_full\":{\"title\":\"Refit on full data\",\"description\":\"After evaluation, refit the best model on the combined training and test data.\",\"type\":\"boolean\",\"default\":false}},\"$defs\":{\"PresetsType\":{\"title\":\"PresetsType\",\"description\":\"Pre-built training presets\",\"oneOf\":[{\"type\":\"string\",\"const\":\"best_quality\",\"description\":\"Best predictive accuracy, at the cost of training and inference speed.\"},{\"type\":\"string\",\"const\":\"medium_quality\",\"description\":\"Medium predictive accuracy with very fast inference and very fast training time.\"}]},\"RegressionMetricType\":{\"title\":\"RegressionMetricType\",\"description\":\"The metric to optimize for when selecting the best model.\",\"oneOf\":[{\"type\":\"string\",\"const\":\"root_mean_squared_error\",\"description\":\"Measures the square root of the average squared differences between predicted and actual values.\"},{\"type\":\"string\",\"const\":\"mean_squared_error\",\"description\":\"The average of the squared differences between predicted and actual values.\"}]}}},\"inputs\":{\"input_df\":{\"name\":\"Training dataset\",\"description\":\"Input dataset for training. If no testing dataset is provided, 20% of this dataset will be held out as a test dataset for evaluation.\",\"optional\":false,\"type\":{\"type\":\"dataset\",\"dataset\":{\"role\":\"TRAINING\",\"columnsTypeSpecs\":{\"target_column\":{\"name\":\"Target column\",\"isTarget\":true,\"allowMultiple\":false,\"optional\":false,\"supportedTypes\":[{\"type\":\"grouped\",\"grouped\":\"NUMERIC\"}]}}}}},\"test_df\":{\"name\":\"Test dataset\",\"description\":\"Input dataset for testing. Used for evaluating the best model only.\",\"optional\":true,\"type\":{\"type\":\"dataset\",\"dataset\":{\"role\":\"TEST\",\"columnsTypeSpecs\":{}}}}},\"name\":\"AutoGluon Tabular Regression Trainer\",\"description\":\"Regression with AutoGluon TabularPredictor\",\"experimental\":false,\"type\":\"GENERIC\",\"version\":\"0.388.0\",\"trainerId\":\"ri.models..trainer.autogluon_tabular_regression\"}]}"
    },
    "errorResponses": []
  }
}
```
