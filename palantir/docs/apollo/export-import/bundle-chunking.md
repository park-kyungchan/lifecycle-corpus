---
title: "Documentation | Export Pipelines > Bundle chunking"
source_url: "https://www.palantir.com/docs/apollo/export-import/bundle-chunking/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-05"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Bundle chunking

Bundle chunking allows Bundles to be split into multiple files that can be imported individually — and out of order — into a Target Hub. Once you have imported all chunks of a Bundle to the Target Hub, the Bundle will then be processed.

Bundle chunking is helpful when you have a physical limit on the transfer medium, such as 4GB DVDs, or have reliability issues related to downloading and uploading large Bundles, for example, 10 GB+. This guide will walk through how to [set up Bundle chunking](#set-up-bundle-chunking).

## Prerequisites

You must have an Export Pipeline to set up Bundle chunking. [Learn more about creating Export Pipelines](/docs/apollo/export-import/create-pipeline/).

## Set up Bundle chunking

1. Navigate to the Export application and select an Export Pipeline. In the **Build settings** section of the Pipeline settings, input a **Max transfer size** between 4 to 16 GB. If you change the size limit in the future, the updated maximum transfer size will only apply to Bundles created after the change. As such, it is best to set a good initial value that works, for example, 4 GB is the typical size of a DVD. <br><br>
   ![Bundle chunking setting](/docs/resources/apollo/export-import/bundle-chunking-setting.png) <br><br>
2. Navigate to the Export Pipeline and [build a Bundle](/docs/apollo/export-import/create-export-bundle/). If the total Bundle size is larger than the max transfer size specified in the previous step, the Bundle will be chunked. <br><br>
   ![Bundle chunking Export status section](/docs/resources/apollo/export-import/bundle-chunking-export-status-section.png) <br><br>
3. Navigate to the **Downloads** tab of the Bundle. You can view the size of each chunk, download chunks individually, or bulk download chunks in the **Bundle chunks** section. <br><br>
   ![Bundle chunking chunks section](/docs/resources/apollo/export-import/bundle-chunking-chunks-section.png)
   ![Bundle chunking download](/docs/resources/apollo/export-import/bundle-chunking-download.png) <br><br>
4. Download and import the chunks into [another Target Hub](#import-chunks-into-a-target-hub).

## Import chunks into a Target Hub

1. Navigate to the Import application in the Target Hub. Drag-and-drop or choose the chunks you want to upload. <br><br>
   ![Bundle chunking upload section](/docs/resources/apollo/export-import/bundle-chunking-upload-section.png) <br><br>
2. Once the upload is finished, navigate to the Export Pipeline in the Import application. You can select either **View Bundle** or the Pipeline link from the successful upload. You can view the new chunked Bundle in the Pipeline's Import inbox. <br><br>
   ![Bundle chunking upload](/docs/resources/apollo/export-import/bundle-chunking-upload.png) <br><br>
3. Until all chunks have been uploaded, the Bundle status will display which chunks still need to be uploaded. Once all chunks are received, the Bundle import will be processed. After the Bundle has been processed, it is successfully imported into the Target Hub for use. <br><br>
   ![Bundle chunking import pending](/docs/resources/apollo/export-import/bundle-chunking-import-pending.png)
   ![Bundle chunking import success](/docs/resources/apollo/export-import/bundle-chunking-import-success.png)
